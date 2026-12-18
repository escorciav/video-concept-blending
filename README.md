# [DEPRECATED, [NOW:HERE](https://github.com/ZhangT-tech/MoCA-Video)] Creative Blending in Videos

Deprecated because the branch/scope diverged from my suggested strategy.

## Post-morten

1. I'll never know if I was right, i.e., co-authors preferred "losing" over validating that an agent/workflow based on Frontier models was enough.
  Ja! That's before Michael J. Black posted about Astra.
  🤞 My co-authors stop being obsessed with losing, even though they haven't told me, _"Wow, you saw this 1+ years before MJB."_

    **Lesson**: _"You can bring a horse to the river, but cannot force it to drink."_
    Do not waste time or energy with wild horses. Go for a bike ride instead, i.e., focus on your gigs. If you get rich, buy a 4x4 Jeep. Eventually, time will give you the reason & you can horn your 4x4 and prod the beasts.

2. Lack of commitment compounds with bad luck.
  Is it lack of commitment when an IC, who hasn't published >2 papers as 1st author, splits her time & energy with multiple projects?
  As time, we cannot control bad luck. It just passes. As lack of commitment compounds with both,
    
    **Lesson**: _"Track & monitor when ICs are splitting their bets. Adjust your stake accordingly."_

3. Bad luck is inevitable, but foreseeable.
  Top-tier conferences' acceptance rates (AR) are <30%, but lottery odds are worse.
  Moreover, Bayes `P(Accept | S) = AR * P(S | Accepted) / P(S)` tells us that we have a say in our luck.
  And, after any rejection, one can run a posterior update 🤓.
  Sure, reviews are stochastic. Thus, it's naive to blindly obey or try to follow reviewers' feedback.

    To be fair, we're unlucky once. Twice if we count the desk rejection due to anonymous GitHub expiration. Then, reviewers (WACV & NeurISP Workshop) got nitpicky imho. C'mon, the latter are 2nd- and 3rd-tier venues. I've seen worse work than ours accepted at the top-tier venues.

    **Lesson**: Ask your fav AI reasoning model to run Bayes for every submission, and posterior update after decisions. As part of the posterior update, make sure to distill >=2 next steps for your submission from the reviews. IMHO, 2 = 1 technical & 1 non-technical, >2: N to N/2 ratio.

4. Strong IC and politeness don't imply an excellent project lead + manager.
   Someone can be a great IC, polite and good at setting up & orchestrating stuff that he masters. Yet, he can also fail spectacularly leading & managing a project outside his area of expertise.

   **Lesson**: _"Don't commit till you observe equal commitment & respect."_
   In the age of AI, if senior people don't participate in Slack with a remote team. They're not worth working with.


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
