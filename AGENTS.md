# ComfyUI Anime Studio — Shared Project Rules & Current State

> 本文件仅保留**跨系统、跨账号通用**的唯一真相（≤ 50 行）。设备与账号专属信息写进 `LOCAL.md`（已在 `.gitignore` 中忽略；新环境从 `LOCAL.example.md` 复制）。

## 文档维护铁律
- 本文件只留**当前生效结论**，方案变更时**原地重写覆盖**，严禁“叠盒子”；过程记录放 `HISTORY.md`，配方与模板放 `PROMPTS.md`。
- 严禁把 API Key / Token / 账号邮箱 / 个人本地路径写入任何受 Git 跟踪的文件。
- **环境洁净**：临时脚本/中间产物一律放在项目根已忽略的 `tmp/`（数据素材放已忽略的 `datasets/`），不污染系统盘或其他目录；优先用 `uv` / `pnpm` 等隔离工具，禁止全局 `pip install`。
- Git 提交信息统一使用中文。

## 协作约束
- **先查文档再干活**：写提示词/配 LoRA/改工作流前**必须先查阅 `PROMPTS.md`、`LORA_TRAINING.md`、`HISTORY.md`、`characters/` 专属档案及已收录的 B 站参考链接**，严禁丢开既定经验凭感觉重造。
- 能通过检索/查源码确认的技术事实，直接查证，不要反问用户。
- **禁止凭推理硬造 ComfyUI 方案**：优先查证 Reddit / GitHub / Civitai / ComfyUI 官方模板等经社区长期验证的成熟方案，排除引流/卖课营销号。
- 严禁向用户推荐付费/抢先体验（Early Access）模型（注意 Civitai 匿名 API 会隐藏抢先状态）。
- 拒绝手搓脆弱黑盒工作流 JSON；优先官方模板与经源码校验的节点（如 `rgthree-comfy` `Power Lora Loader`）。
- 实操按单一明确步骤推进，不一次倾倒多套冲突做法。

## 云端部署与极省算力策略（跨账号通用）
- **双端并行协作（共用 `MyDrive/ComfyUI_Data/`）**：
  - **Colab 主力**：[ComfyUI_Colab_Krea2_Anima.ipynb](ComfyUI_Colab_Krea2_Anima.ipynb)（开画切 **L4 24GB**，`drive_symlink` 秒软链，支持穿透共享文件夹快捷方式）；首次下载用免费 **CPU 运行时**跑第 1→3 步（**0 计算单元**）。
  - **Kaggle 并行/省 CU（`GPU T4 x2`）**：[ComfyUI_Kaggle_Anime_Studio.ipynb](ComfyUI_Kaggle_Anime_Studio.ipynb)（标准 Markdown 排版）。日常只开 `Krea 2`（~14 GB），`PRUNE_UNSELECTED_ENGINES=True` 切引擎自动清大底模防 `/tmp` 爆盘；公开权重走 `hf_xet` 直拉 `/tmp`，后台每 20s 增量回传 `output/` 与 `workflows/`。
- **插件与加速**：第 2 步默认装 `ComfyUI-Manager`、`rgthree-comfy`、`ComfyUI-lyw-MA-Loader`（可视化 LoRA 堆叠/拖图直读参数），`Comfyui-K2-Editorial` 改为按需开关（默认 `False`：纯文本装配器，未收录紫妹 HDD 形态），另装 `comfy-kitchen`；第 5A 步按 GPU 自动开关 `fp8_matrix_mult`（`sm_89+` 启用，T4 跳过），保留 `cublas_ops` 与 `--enable-cors-header *`；隧道用 `cloudflared`（`--protocol http2`）+ `pinggy` 备选，**禁用** `colab_proxy`。
- **用完必关**：Colab 结束点「断开连接并删除运行时」；Kaggle 结束点「Stop Session」。

## 创作硬规则
- **默认分辨率**：**一律默认 `2K` 档（`2.0～2.25 MP` 或二采 `1.2 MP × 1.75 ≈ 2616×1472 / 1600×2408`）**，确保 Krea 2 一采短边或二采后足够锐利；**禁止硬直出 4K**（满意成品另走 `anime_upscale_4k.json`：`RealESRGAN_x4plus_anime_6B` 4× → `lanczos` 缩回 `3840×2160`）。
- **Turbo `CFG 1.0` 避坑**：**严禁在 Krea 2 Turbo 正向提示词里写 `no text / no watermark / no halo` 等否定词**（不认否定词，越写越反噬）。
- **角色提示词规范**：**官方角色名 + 作品名仅作增强项，角色本身的正常外貌描述不可省略**（如发色/瞳色/发型/标志物；**触发词含颜色词如 `purple sister` 时，未训 TE 会被 `Qwen3-VL-4B` 当字面色词染成深紫，必须写回发色/瞳色**）；冷门 IP 走 `Qwen 2.1 Edit` 或专项自训角色 LoRA。
- **全流程**：二次元单图/壁纸/波普海报 + **角色立绘 → 透明底抠图 → 标准三视图 → 保脸换装 → 同角色视频关键帧**。

## 现役三引擎配置（全部免费公开）
1. **引擎一 · Krea 2 Turbo Int8（`32～37s` 热跑 2K / 日常主力）**
   - 成品工作流：`workflows/krea2_int8_f4_2stage.json`（扁平无子图，`Power Lora Loader` + **二阶段 `bicubic 1.75×` 精修**：`10 步 euler/simple` → `start_at_step=8/12` → `VAEDecodeTiled 512/64`）。注：新版前端 `Power Lora Loader` 存在截断后排 LoRA bug（仅显示前 14 项），选角色/后排 LoRA 优先用 **`ComfyUI-lyw-MA-Loader`**。
   - 核心权重：`krea2_turbo_int8_convrot` + `qwen3vl_4b_fp8_scaled` + `qwen_image_vae`。
   - **自训角色 LoRA**（复用手册见 [LORA_TRAINING.md](LORA_TRAINING.md)）：[Train_Krea2_PurpleSister_LoRA.ipynb](Train_Krea2_PurpleSister_LoRA.ipynb)（`musubi-tuner` × L4 `krea2_raw_int8_convrot` + `768` 桶 + `krea2_shift`）；成品 **`purple_sister_krea2_v2.safetensors`**（`v1` 1020 步 + 6 张眼部特写精修 368 步，`1.0` + `Lumen 0.65～0.75`，必显式写淡粉发/深蓝紫→冰蓝瞳；特写补 `⏻` 可走 `Qwen 2.1 Edit`）。
   - **LoRA 实测坐标**（详见 `PROMPTS.md`）：**`Krea2_Lumen.safetensors`**（`0.80～0.95`，**须配深阴影 + 明确光源逆光**，忌白亮平光）与 **`AURORAL-1.1`（`1.15 / clip=0`）+ `Krea2Rella`（`0.40`）** 已实测通过；`Krea_2_in_real`（混叠及单核 `0.90` 均测）人物本体精致度未达预期，暂不入主力；`kazutake-hazano` 偏纯 2D 手绘水彩感；`NIJISIS_krea2_V_2` 画质极高但偏 **2.5D 奇幻页游风**；`F4 六核`（总权重 `2.22` + `er_sde`）过拟合发糙。
   - *默认关闭备用*：`BArtstyle V2`（简洁平涂）、`krea2_style_reference`（仅在画白底全身时测过并丢失光晕，实际参考图用法尚未充分实测，体积仅 ~400 MB，按需开启）。
2. **引擎二 · MOSS-Image SFT 满血版（高听话度 / 中英文波普海报，25 步、`CFG 2.5`、`SLG = False`）**
   - 权重：`moss_image_sft_bf16` + `qwen3.5_9b_int8_convrot` + `flux2-vae_small`。
3. **引擎三 · Qwen Image 2.1 Turbo Edit 满血底模版（10 图参考：三视图 / 换装 / 关键帧 / 去背景）**
   - 权重：`qwen_image_2.1_turbo_bf16` + `qwen3vl_8b_int8_convrot` + `qwen3.5_9b_pe_i2i` + `qwen_image_2.1_vae_bf16`。
4. **共用超分（全引擎通用后处理）**：[anime_upscale_4k.json](workflows/anime_upscale_4k.json)（`RealESRGAN_x4plus_anime_6B.pth` 4× → `lanczos` 缩回 `3840×2160`，竖图改 `2160×3840`）。
5. **主力接力流**：[moss_layout_to_krea2_refine.json](workflows/moss_layout_to_krea2_refine.json)（`MOSS` 25 步 `CFG 2.5` 打布局 → 像素桥接 → `Krea 2` **`denoise 0.25～0.40`** 精修收尾，防洗掉脸型/眼睛/配饰）。
6. **已明确淘汰/否决**：SDXL（`Hassaku`/`WAI`）、`Anima`、`Krea2_MangaTint_HeartbeatPrelude`、`MiniMax-H3-Image`、`Krea 2 Raw` 52 步日常流、`qwen21_ref_to_krea2_refine` 跨引擎低重绘润色、`ComfyUI-Krea2Edit` + `krea2-identity-edit`、日常自训角色 LoRA 主路径（不稳定且每角色重训成本过高）。
