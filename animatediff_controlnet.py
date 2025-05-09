"""
AnimateDiff Pipeline with optional ControlNet Depth Conditioning.
Combines functionalities from AnimateDiffVideoToVideoPipeline (original)
and AnimateDiffControlNetPipeline with ZoeDetector for depth.
Refactored for common pipeline execution.
"""
from io import BytesIO
from pathlib import Path

import imageio
import requests
import torch
from diffusers.utils import export_to_gif
from PIL import Image
from diffusers import MotionAdapter # Common import


def load_video(file_path: str, dump_path: str | None = None) -> list[Image.Image]:
    """Helper function to load videos"""
    images = []

    if dump_path and Path(dump_path).exists():
        print(f"File {dump_path} exists. Using cached version.")
        file_path = dump_path
    elif dump_path:
         Path(dump_path).parent.mkdir(parents=True, exist_ok=True)

    if file_path.startswith(('http://', 'https://')):
        response = requests.get(file_path)
        response.raise_for_status()
        content = BytesIO(response.content)
        vid_format = 'GIF-PIL' if file_path.lower().endswith('.gif') else None
        vid = imageio.get_reader(content, format=vid_format)
    else:
        vid = imageio.get_reader(file_path)

    for frame_data in vid:
        pil_image = Image.fromarray(frame_data)
        images.append(pil_image)

    if dump_path and not Path(dump_path).exists():
        if Path(dump_path).suffix.lower() == ".gif":
            print(f"Dumping source video to: {dump_path}")
            rgb_images = [img.convert("RGB") for img in images]
            imageio.mimsave(dump_path, rgb_images, fps=10)
        else:
            # Original script only supported GIF dump, maintaining that for simplicity
            # Consider raising an error or handling other formats if needed
            raise ValueError(f"Dumping source video to formats other than GIF ('{Path(dump_path).suffix}') is not handled (yet). PR welcome!")
    elif dump_path and Path(dump_path).exists():
        print(f"File {dump_path} already exists. Skipping overwrite of dump.")
    return images


if __name__ == "__main__":
    # Set to False to use original AnimateDiffVideoToVideoPipeline
    USE_DEPTH_CONDITIONING = True
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32

    base_model_id = "SG161222/Realistic_Vision_V5.1_noVAE"

    input_video_url = "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/diffusers/animatediff-vid2vid-input-1.gif"
    output_dir = Path("./animatediff-gist")
    output_dir.mkdir(parents=True, exist_ok=True)
    source_dump_path = output_dir / "source_video.gif"

    print(f"Loading input video from: {input_video_url}")
    input_video_frames = load_video(input_video_url, dump_path=str(source_dump_path))

    pipe = None
    pipeline_kwargs = {
        "generator": torch.Generator(device="cpu").manual_seed(42), # Generator on CPU for reproducibility
    }
    output_gif_filename = ""

    if USE_DEPTH_CONDITIONING:
        print("Mode: AnimateDiffControlNetPipeline with Depth Conditioning (AnimateLCM based).")
        from diffusers import AnimateDiffControlNetPipeline, AutoencoderKL, ControlNetModel, LCMScheduler
        from controlnet_aux.processor import ZoeDetector

        print("Loading ControlNet depth model...")
        if Path("./models/control_v11f1p_sd15_depth.pth").exists():
            controlnet = ControlNetModel.from_single_file(
                "./models/control_v11f1p_sd15_depth.pth", torch_dtype=dtype
            ).to(device)
        else:
            raise ValueError(f"Ensure 'control_v11f1p_sd15_depth.pth' is in the correct path or download it from https://huggingface.co/lllyasviel/ControlNet-v1-1/resolve/main/models/control_v11f1p_sd15_depth.pth")

        print("Loading AnimateLCM Motion Adapter...")
        motion_adapter = MotionAdapter.from_pretrained("wangfuyun/AnimateLCM", torch_dtype=dtype).to(device)
        print("Loading VAE (stabilityai/sd-vae-ft-mse)...")
        vae = AutoencoderKL.from_pretrained("stabilityai/sd-vae-ft-mse", torch_dtype=dtype).to(device)

        print("Initializing AnimateDiffControlNetPipeline...")
        pipe = AnimateDiffControlNetPipeline.from_pretrained(
            base_model_id, motion_adapter=motion_adapter, controlnet=controlnet, vae=vae, torch_dtype=dtype
        ).to(device)

        pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config, beta_schedule="linear")
        print("Loading AnimateLCM LoRA weights...")
        pipe.load_lora_weights("wangfuyun/AnimateLCM", weight_name="AnimateLCM_sd15_t2v_lora.safetensors", adapter_name="lcm-lora")
        pipe.set_adapters(["lcm-lora"], adapter_weights=[0.8])

        print("Initializing ZoeDetector for depth map generation...")
        try:
            depth_detector = ZoeDetector.from_pretrained("lllyasviel/Annotators", cache_dir="./annotators_cache").to(device)
        except Exception as e:
            print(f"Failed to load ZoeDetector: {e}. Ensure 'controlnet_aux' is installed.")
            exit(1)

        print("Generating depth conditioning frames...")
        conditioning_frames = []
        with pipe.progress_bar(total=len(input_video_frames)) as progress_bar:
            for frame_pil in input_video_frames:
                depth_map_pil = depth_detector(frame_pil, detect_resolution=384, image_resolution=512)
                conditioning_frames.append(depth_map_pil)
                progress_bar.update()

        pipeline_kwargs.update({
            "prompt": "a panda, playing a guitar, on a boat, in the ocean, high quality",
            "negative_prompt": "bad quality, worst quality, blurry, deformed, ugly, watermark, text",
            "conditioning_frames": conditioning_frames,
            "num_inference_steps": 10,
            "guidance_scale": 2.0,
            "num_frames": len(input_video_frames),
        })
        output_gif_filename = "adiff-control-depth_edited.gif"

        if device == "cuda":
            pipe.enable_model_cpu_offload()

    else: # Original AnimateDiffVideoToVideoPipeline logic
        print("Mode: Original AnimateDiffVideoToVideoPipeline.")
        from diffusers import AnimateDiffVideoToVideoPipeline, DDIMScheduler

        print("Loading original Motion Adapter (guoyww/animatediff-motion-adapter-v1-5-2)...")
        adapter_orig = MotionAdapter.from_pretrained("guoyww/animatediff-motion-adapter-v1-5-2", torch_dtype=dtype)

        print("Initializing AnimateDiffVideoToVideoPipeline...")
        pipe = AnimateDiffVideoToVideoPipeline.from_pretrained(
            base_model_id, motion_adapter=adapter_orig, torch_dtype=dtype
        )

        print("Setting DDIMScheduler...")
        scheduler_orig = DDIMScheduler.from_pretrained(
            base_model_id, subfolder="scheduler", clip_sample=False,
            timestep_spacing="linspace", beta_schedule="linear", steps_offset=1,
        )
        pipe.scheduler = scheduler_orig
        pipe.to(device)

        pipeline_kwargs.update({
            "prompt": "panda playing a guitar, on a boat, in the ocean, high quality",
            "negative_prompt": "bad quality, worse quality, blurry",
            "video": input_video_frames, # API uses 'video' here
            "guidance_scale": 7.5,
            "num_inference_steps": 25,
            "strength": 0.5,
        })
        output_gif_filename = "./adiff-ctrlnet_edited.gif"

        pipe.enable_vae_slicing()
        if device == "cuda":
            pipe.enable_model_cpu_offload()

    # Common Pipeline Execution
    if pipe and pipeline_kwargs and output_gif_filename:
        print(f"🔥 Running pipeline for {output_gif_filename}...")
        output = pipe(**pipeline_kwargs)
        output_frames_pil = output.frames[0]

        # Common: Export to GIF
        output_gif_path = output_dir / output_gif_filename
        print(f"Exporting output to: {output_gif_path}")
        export_to_gif(output_frames_pil, str(output_gif_path), fps=8)
        print("Done 🎉")
    else:
        print("Pipeline, arguments, or output filename not properly set. Skipping generation.")
