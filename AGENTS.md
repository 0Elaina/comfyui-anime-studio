# ComfyUI Anime Studio — Shared Project Rules & Current State

> 本文件仅保留**跨系统、跨账号通用**的唯一真相（≤ 50 行）。设备与账号专属信息写进 `LOCAL.md`（已在 `.gitignore` 中忽略；新环境从 `LOCAL.example.md` 复制）。

## 文档维护铁律
- 本文件只留**当前生效结论**，方案变更时**原地重写覆盖**，严禁“叠盒子”；过程记录放 `HISTORY.md`，配方与模板放 `PROMPTS.md`。
- 严禁把 API Key / Token / 账号邮箱 / 个人本地路径写入任何受 Git 跟踪的文件。
- Git 提交信息统一使用中文。

## 协作约束
- 能通过检索/查源码确认的技术事实，直接查证，不要反问用户。
- 严禁向用户推荐付费/抢先体验（Early Access）模型（注意 Civitai 匿名 API 会隐藏抢先状态）。
- 拒绝手搓脆弱黑盒工作流 JSON；优先官方模板与经源码校验的节点（如 `rgthree-comfy` `Power Lora Loader`）。
- 实操按单一明确步骤推进，不一次倾倒多套冲突做法。

## 云端部署与极省算力策略（跨账号通用）
- **运行时分工**：首次下载模型用免费 **CPU 运行时**跑笔记本第 1→3 步（**0 计算单元**）；开画切 **L4 24GB**（或同级 Ada/Ampere 卡）跑第 1→2→3（`drive_symlink` 秒软链）→5A→5B。
- **真直传防丢**：第 3 步使用 **Google Drive API v3 分片直传**（64 MB chunk + 校验云端 `file_id` 与字节数，绕开 DriveFS 假成功）。
- **加速与隧道**：第 2 步装 `rgthree-comfy` 与 `comfy-kitchen`；第 5A 步默认 `--fast fp8_matrix_mult cublas_ops` 与 `--enable-cors-header *`；隧道用 `cloudflared`（`--protocol http2`，后台非阻塞）+ `pinggy` 备选，**禁用** `colab_proxy`。
- **用完必关**：每次结束务必「断开连接并删除运行时」。

## 创作硬规则
- **默认分辨率**：**一律默认 `2K` 档（`2.0～2.25 MP` 或二采 `1.2 MP × 1.75 ≈ 2616×1472 / 1600×2408`）**，确保 Krea 2 一采短边或二采后足够锐利；**禁止硬直出 4K**（成品按需 `RealESRGAN` 超分）。
- **Turbo `CFG 1.0` 避坑**：**严禁在 Krea 2 Turbo 正向提示词里写 `no text / no watermark / no halo` 等否定词**（不认否定词，越写越反噬）。
- **全流程**：二次元单图/壁纸/波普海报 + **角色立绘 → 透明底抠图 → 标准三视图 → 保脸换装 → 同角色视频关键帧**。

## 现役三引擎配置（全部免费公开）
1. **引擎一 · Krea 2 Turbo Int8（`32～37s` 热跑 2K / 日常主力）**
   - 成品工作流：`workflows/krea2_int8_f4_2stage.json`（扁平无子图，`Power Lora Loader` + **二阶段 `bicubic 1.75×` 精修**：`10 步 euler/simple` → `start_at_step=8/12` → `VAEDecodeTiled 512/64`）。
   - 核心权重：`krea2_turbo_int8_convrot` + `qwen3vl_4b_fp8_scaled` + `qwen_image_vae`。
   - **LoRA 实测坐标**（详见 `PROMPTS.md`）：**`Lumen v1.0`** 仍为现代二次元精致度标杆；`kazutake-hazano` 偏纯 2D 手绘水彩感；`NIJISIS_krea2_V_2` 画质极高但偏 **2.5D 奇幻页游风**；`F4 六核`（总权重 `2.22` + `er_sde`）过拟合发糙；**待测**：`Krea_2_in_real`、`Krea2Rella`、`AURORAL-1.1`。
   - *默认关闭备用*：`BArtstyle V2`（简洁平涂）、`krea2_style_reference`（白底全身退化，仅留近景/有背景参考）。
2. **引擎二 · MOSS-Image SFT 满血版（高听话度 / 中英文波普海报，25 步、`CFG 2.5`、`SLG = False`）**
   - 权重：`moss_image_sft_bf16` + `qwen3.5_9b_int8_convrot` + `flux2-vae_small`。
3. **引擎三 · Qwen Image 2.1 Turbo Edit 满血底模版（10 图参考：三视图 / 换装 / 关键帧 / 去背景）**
   - 权重：`qwen_image_2.1_turbo_bf16` + `qwen3vl_8b_int8_convrot` + `qwen3.5_9b_pe_i2i` + `qwen_image_2.1_vae_bf16`。
4. **共用超分**：`RealESRGAN_x4plus_anime_6B.pth`。
5. **已明确淘汰**：SDXL（`Hassaku`/`WAI`）、`Anima`、`Krea2_MangaTint_HeartbeatPrelude`、`MiniMax-H3-Image`、`Krea 2 Raw` 52 步日常流。
