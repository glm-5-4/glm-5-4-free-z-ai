# glm-5-4-free

Workspace profile and effort-tier calculator for Zhipu AI's **GLM-5.4** (released November 23, 2026)—the first **Loop Transformer** coding and agentic model on Z.ai.
<img width="1376" height="768" alt="images1" src="https://github.com/user-attachments/assets/e8603a0c-2334-48cc-b63e-c087f3991398" />
<img width="1200" height="896" alt="images2" src="https://github.com/user-attachments/assets/39a09a49-a721-441c-897b-ad0c164098ad" />

> [!TIP]
> GLM-5.4 loops 28 middle layers of its ~750B base model across two gated progressive passes, reaching 2T–3T class reasoning depth while cutting Coding Plan credit burn by ~33% relative to GLM-5.3.

<img width="640" height="480" alt="images3" src="https://github.com/user-attachments/assets/9f259a7a-ef7e-475d-8b0e-e9121608d509" />
<img width="780" height="435" alt="images4" src="https://github.com/user-attachments/assets/2ab9f1f5-ba0c-434a-a953-8f90d521ab70" />

<sub>Z.ai Chat, ZCode, and Loop Transformer effort controls</sub>

## Loop Transformer & Multimodal Specs

- **Context & Vision**: Native `1M`-token context window accepting text, screenshots, architecture diagrams, and video frames with four thinking effort levels (`Low`, `Medium`, `High`, `Max`).
- **Benchmark Standing**: Scored **33.2 / 60 (55.3%)** on *King Bench 4* at Max effort (ahead of Kimi K3.1 Pro and Qwen 4 Max) and achieved a **51.1%** win rate over GLM-5.3 across 200 coding evaluations.
- **Ecosystem Access**: Live across **Z.ai Chat**, **ZCode**, **Claude Code** integrations, and the **GLM Coding Plan** (with a `1.5×` weekly quota boost for subscribers; standalone pay-as-you-go API and open weights pending safety review).


<img width="1376" height="768" alt="images5" src="https://github.com/user-attachments/assets/c4346dea-388c-4644-89b7-fe741473aac0" />
<img width="1200" height="896" alt="images6" src="https://github.com/user-attachments/assets/09f8542c-16b9-4c6d-a19f-b0b8b65b14f9" />
<img width="1376" height="768" alt="images7" src="https://github.com/user-attachments/assets/2e887589-5d91-4a1c-96fa-dd92ba1b16c4" />

<sub>King Bench 4 evaluations and 1M-token coding traces</sub>

## Quota & Effort Helper (`glm54_kit/`)

Estimate Coding Plan weekly credit usage across effort tiers with `glm54_kit/quota.py` (`configs/loop_effort.yaml`).



<img width="1264" height="848" alt="images8" src="https://github.com/user-attachments/assets/89a8d622-d425-485b-bd06-3b51daf7f1a4" />
<img width="1200" height="630" alt="images9" src="https://github.com/user-attachments/assets/a08ac925-ff54-4ffd-af40-181439c02d92" />

<sub>ZCode integration and vision-assisted debugging captures</sub>
