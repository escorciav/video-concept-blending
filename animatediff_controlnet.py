"""AnimateDiffControlNetPipeline

https://huggingface.co/docs/diffusers/en/api/pipelines/animatediff#animatediffcontrolnetpipeline

Credits and License
HF Diffusers
AnimateDiff
"""
from io import BytesIO
from pathlib import Path

import imageio
import requests
import torch
from diffusers import AnimateDiffVideoToVideoPipeline, DDIMScheduler, MotionAdapter
from diffusers.utils import export_to_gif
from PIL import Image


def load_video(file_path: str, dump=None):
    """Helper function to load videos"""
    images = []

    # Trival cache to avoid re-downloading the same file
    if dump and Path(dump).exists():
        print(f"File {dump} exists. Skipping download.")
        file_path = dump

    if file_path.startswith(('http://', 'https://')):
        # If the file_path is a URL
        response = requests.get(file_path)
        response.raise_for_status()
        content = BytesIO(response.content)
        vid = imageio.get_reader(content)
    else:
        # Assuming it's a local file path
        vid = imageio.get_reader(file_path)

    for frame in vid:
        pil_image = Image.fromarray(frame)
        images.append(pil_image)

    if dump and not Path(dump).exists():
        if Path(dump).suffix == ".gif":
            export_to_gif(images, f"{dump}")
        else:
            raise ValueError("Unsupported file format for dump. Only .gif is supported.")
    elif dump and Path(dump).exists():
        print(f"File {dump} already exists. Skipping overwrite.")

    return images


if __name__ == "__main__":
    # Load the motion adapter
    adapter = MotionAdapter.from_pretrained("guoyww/animatediff-motion-adapter-v1-5-2", torch_dtype=torch.float16)
    # load SD 1.5 based finetuned model
    model_id = "SG161222/Realistic_Vision_V5.1_noVAE"
    pipe = AnimateDiffVideoToVideoPipeline.from_pretrained(model_id, motion_adapter=adapter, torch_dtype=torch.float16)
    scheduler = DDIMScheduler.from_pretrained(
        model_id,
        subfolder="scheduler",
        clip_sample=False,
        timestep_spacing="linspace",
        beta_schedule="linear",
        steps_offset=1,
    )
    pipe.scheduler = scheduler

    # enable memory savings
    pipe.enable_vae_slicing()
    pipe.enable_model_cpu_offload()

    video = load_video("https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/diffusers/animatediff-vid2vid-input-1.gif",
                       dump="./animatediff-gist/source.gif")

    output = pipe(
        video = video,
        prompt="panda playing a guitar, on a boat, in the ocean, high quality",
        negative_prompt="bad quality, worse quality",
        guidance_scale=7.5,
        num_inference_steps=25,
        strength=0.5,
        generator=torch.Generator("cpu").manual_seed(42),
    )
    frames = output.frames[0]
    export_to_gif(frames, "./animatediff-gist/adiff-ctrlnet_edited.gif")
