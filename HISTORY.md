# 迭代归档日志（按需查阅）

## 2026-12-26 — 基础设施与初轮排查（[原始部署对话](conversation://43a28d58-a549-4f48-9d5a-2c0920504476)）
- 建立 Colab (L4 24GB) + Google Drive (5TB) 持久化架构，弃用 `colab_proxy`，改用后台非阻塞 `cloudflared --protocol http2` + `--enable-cors-header *`。
- `Krea 2 Turbo` + `Lumen v1.0` 一发直出壁纸级雪夜贩卖机少女；淘汰 SDXL（`Hassaku`/`WAI`）、`Anima`、`Krea2_MangaTint_HeartbeatPrelude`、`MiniMax-H3-Image`、`Krea 2 Raw` 52 步日常流。

## 2026-12-27 — 三引擎、Drive API v3 根治与 `2616×1472` 二阶段实测（[方案校准对话](conversation://ae44bc43-796d-4c74-aad6-80e3635f6f5f)）
- **工程突破**：笔记本第 3 步改为 **Google Drive API v3 分片直传**（64 MB chunk + `file_id`/字节强校验，实测 `45～49 MB/s`，根治 DriveFS 假成功）；新增 `rgthree-comfy`、`comfy-kitchen` 与 `--fast fp8_matrix_mult cublas_ops`；产出扁平无子图成品工作流 `workflows/krea2_int8_f4_2stage.json`。
- **实测画风坐标（均 `euler`/`er_sde` + 二采 `1.75×`）**：
  - `Lumen v1.0`：综合精致度与现代二次元平衡仍居第一。
  - `F4 六核`（`1600×2408`，总权重 `2.22` + `er_sde`）：一发跑通但过拟合发糙（`tekito_midori` + `yoneyama-mai` 碎笔触显脏）。
  - `NIJISIS_krea2_V_2` + `masterpieces-v51`（`2616×1472`，`euler`）：**画质炸裂但偏 2.5D 奇幻页游厚涂**，不适合纯 2D 二次元。
  - `kazutake-hazano_k2_v1` + `masterpieces-v51`（`2616×1472`，`euler`）：纯 2D 日系海街氛围到位，但偏手绘水彩轻小说感，精致度仍逊 `Lumen`。
  - 白底全身初测：`Style Ref`（冷跑 `302s` 丢失光晕）、`BArtstyle V2`（热跑 `33s` 偏平）、裸 Krea 2 `2.25 MP`（热跑 `36.5s` 偏平）、裸 MOSS BF16（冷跑 `354s` 细节优于裸 Krea 2 但仍逊高精 LoRA）。
- **多端 Git 化收尾**：新增 `.gitignore`、`LOCAL.example.md`、`LOCAL.md`（gitignored，隔离本机硬件与账号信息），精简重写 `AGENTS.md` / `PROMPTS.md` / `HISTORY.md`。
- **Kaggle 双端分本跑通与新配方认可**：
  - 将双端方案拆分为纯净双本：还原 [ComfyUI_Colab_Krea2_Anima.ipynb](ComfyUI_Colab_Krea2_Anima.ipynb)，新增 [ComfyUI_Kaggle_Anime_Studio.ipynb](ComfyUI_Kaggle_Anime_Studio.ipynb)（标准 Markdown 格、公开权重走 `hf_xet` 直拉 `/tmp` + `/kaggle/input/` 秒软链、Drive API v3 仅拉私有 LoRA/`workflows`/`input` 并每 20s 后台回传 `output/` 与 `workflows/`、T4 `sm_75` 自动跳过 `fp8_matrix_mult`）及一次性取凭证脚本 [scripts/kaggle_gdrive_oauth.py](scripts/kaggle_gdrive_oauth.py)。
  - **Kaggle T4 实测闭环**：成功拉起 ComfyUI，**`AURORAL-1.1`（`1.15 / clip=0`）+ `Krea2Rella`（`0.40`）** 在 `2616×1472` 横版车厢壁纸上**实测通过认可**；搭建独立 4K 超分工作流（`RealESRGAN_x4plus_anime_6B` → `lanczos` `3840×2160`）。
  - **`Krea_2_in_real` 实测收尾**：先后对比 `masterpieces-v51` 混叠版（原始与精装提示词）及作者推荐单核 `0.90`（去 `illustration`/质量词，配真实摄影景深语境），人物本体与精致度仍未达到预期，暂不列入主力，后续改从 B 站/社区调研更多纯二次元高精方案。
  - **角色二创一致性调研与否决项归档**：实测官方 `image_qwen_image_2_1_turbo_image_edit.json` 可从 `192×320` 小原图准确锁死 Purple Sister（紫妹）特征（需设 `resolution=1280`、`custom_size=True` 避免照抄原图尺寸）；否决 `qwen21_ref_to_krea2_refine` 跨引擎低重绘润色（`denoise=0.40` 洗丢发卡/瞳纹，`denoise=0.22 + start=10/12` 二采产生彩铅噪点）、`ComfyUI-Krea2Edit` + `krea2-identity-edit` 与 `Comfyui-K2-Editorial`；已删除 `workflows/qwen21_ref_to_krea2_refine.json`。
