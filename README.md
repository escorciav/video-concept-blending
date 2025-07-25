# Creative Blending in Videos

## 1. Video Concept Blending (VCB)

### TODO

- [ ] WP1: A better baseline
  - [ ] Scoop sanity check with Flux Kontext
  - [ ] Scoop sanity check with the best open-source t2v & i2v generators ([Wan2.1](https://github.com/Wan-Video/Wan2.1)?, [Pusa v1.0](https://github.com/Yaofang-Liu/Pusa-VidGen), [MAGI-1](https://github.com/SandAI-org/MAGI-1)?, [LTX-Video](https://github.com/Lightricks/LTX-Video)?, ...)
- [ ] WP2: Prompt optimization
  - [ ] Manual prompt tweaking for concept blending
  - [ ] DSPy your manual insights into a program
- [ ] WP3: Technical contribution targeting creative blending of dynamic affordances (motion, parts, attributes, textures)

## 2. VCB Baselines

**Deprecated as per [Flux Kontext](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev), & MoCA-Video release**

### 1.1 [AnimateDiffControlNetPipeline](https://huggingface.co/docs/diffusers/en/api/pipelines/animatediff#animatediffcontrolnetpipeline)

Base setup

| Source Video | Edited Video |
|--------------|--------------|
| ![Source video](https://gist.githubusercontent.com/escorciav/c37463e2d7a03d8313ebddb5af23bac7/raw/1433ef8c7e637074ce8409eef412884f0cc8ae11/source.gif) | ![Edited video](https://gist.githubusercontent.com/escorciav/c37463e2d7a03d8313ebddb5af23bac7/raw/1433ef8c7e637074ce8409eef412884f0cc8ae11/adiff-ctrlnet_edited.gif) |

### 1.2 Depth Control

| Source Video | Edited Video |
|--------------|--------------|
| ![Source video](https://gist.githubusercontent.com/escorciav/c37463e2d7a03d8313ebddb5af23bac7/raw/1433ef8c7e637074ce8409eef412884f0cc8ae11/source.gif) | ![Edited video](https://gist.github.com/escorciav/c37463e2d7a03d8313ebddb5af23bac7/raw/aa98a843d018125e7590b05cc061ef460aa91c41/adiff-ctrl-depth_edited.gif) |

### i-th. TBD

- [RAVE](https://rave-video.github.io/)
- [DIVE](https://dino-video-editing.github.io/)

## User Study for Video Concept Blending Methods

We are investigating methods that blend two concepts into a coherent, high-quality video. In this study, each participant will see **eight** independent trials. Each trial consists of:

1. **Text/Image Conditioning Prompt**
   A short natural-language description defining the target blend (e.g. "A cat astronaut") &/or an image conditioning.

2. **Reference Video Clip**
   A 3–5 second source clip showing the original concept (e.g. a "A tiger walking through a snowy forest at dawn, but with butterfly wings").

3. **Generated Videos**
   Four 3–5 second videos, each produced by a different blending method (all driven by the same prompt and reference clip).

### Rating Criteria

For each generated video, participants rate on a scale from **0 (worst)** to **5 (best)**:

| Abbreviation | Criterion                       | Definition                                                                                                                                |
| ------------ | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **BQ**       | **Blending Quality**              | How appealing does the generated video combine the semantics of the original entity in the video reference and the image &/Or text conditioning prompt?                  |
| **VC**       | **Video Consistency**                 | How well are the original motion, and temporal coherence preserved (motion is smooth)? |
| **RH**       | **Resilience to Hallucination** | Are there any unnatural artifacts or implausible elements (e.g., floating objects or parts, flickering details)?                  |
| **OQ**       | **Overall Video Quality**               | Overall quality of generated video: clarity, color consistency, creative blending, absence of noise or distortions.            |

For all the criteria above, the higher the better.

## References

1. [MoCA-video](https://zhangt-tech.github.io/MoCA-Page/) [[Victor's (chatgpt) project](https://chatgpt.com/g/g-p-67766e8f45f08191992d25aefa25909b-moca-video-prj/project), code]

2. [FreeBlend](https://petershen-csworld.github.io/FreeBlend/)

4. [MagicEdit](https://magic-edit.github.io/)

3. [MagicMix](https://magicmix.github.io/)
