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
  - 白底全身初测（生成目标为白底全身图）：`Style Ref`（冷跑 `302s`，丢失光晕；非“白底参考图”结论）、`BArtstyle V2`（热跑 `33s` 偏平）、裸 Krea 2 `2.25 MP`（热跑 `36.5s` 偏平）、裸 MOSS BF16（冷跑 `354s` 细节优于裸 Krea 2 但仍逊高精 LoRA）。
- **多端 Git 化收尾**：新增 `.gitignore`、`LOCAL.example.md`、`LOCAL.md`（gitignored，隔离本机硬件与账号信息），精简重写 `AGENTS.md` / `PROMPTS.md` / `HISTORY.md`。
- **Kaggle 双端分本跑通与新配方认可**：
  - 将双端方案拆分为纯净双本：还原 [ComfyUI_Colab_Krea2_Anima.ipynb](ComfyUI_Colab_Krea2_Anima.ipynb)，新增 [ComfyUI_Kaggle_Anime_Studio.ipynb](ComfyUI_Kaggle_Anime_Studio.ipynb)（标准 Markdown 格、公开权重走 `hf_xet` 直拉 `/tmp` + `/kaggle/input/` 秒软链、Drive API v3 仅拉私有 LoRA/`workflows`/`input` 并每 20s 后台回传 `output/` 与 `workflows/`、T4 `sm_75` 自动跳过 `fp8_matrix_mult`）及一次性取凭证脚本 [scripts/kaggle_gdrive_oauth.py](scripts/kaggle_gdrive_oauth.py)。
  - **Kaggle T4 实测闭环**：成功拉起 ComfyUI，**`AURORAL-1.1`（`1.15 / clip=0`）+ `Krea2Rella`（`0.40`）** 在 `2616×1472` 横版车厢壁纸上**实测通过认可**；搭建独立 4K 超分工作流（`RealESRGAN_x4plus_anime_6B` → `lanczos` `3840×2160`）。
  - **`Krea_2_in_real` 实测收尾**：先后对比 `masterpieces-v51` 混叠版（原始与精装提示词）及作者推荐单核 `0.90`（去 `illustration`/质量词，配真实摄影景深语境），人物本体与精致度仍未达到预期，暂不列入主力，后续改从 B 站/社区调研更多纯二次元高精方案。
  - **角色二创一致性调研与否决项归档**：实测官方 `image_qwen_image_2_1_turbo_image_edit.json` 可从 `192×320` 小原图准确锁死 Purple Sister（紫妹）特征（需设 `resolution=1280`、`custom_size=True` 避免照抄原图尺寸）；否决 `qwen21_ref_to_krea2_refine` 跨引擎低重绘润色（`denoise=0.40` 洗丢发卡/瞳纹，`denoise=0.22 + start=10/12` 二采产生彩铅噪点）与 `ComfyUI-Krea2Edit` + `krea2-identity-edit`；已删除 `workflows/qwen21_ref_to_krea2_refine.json`。
  - **收敛回双主力通用路线**：确认不再把自训角色 LoRA 作为日常主路径（不确定性与逐角色重训成本过高）；当前全角色通用主力收敛为 **① `Krea 2 Turbo` 二采 + 风格 LoRA** 与 **② `MOSS → Krea 2` 接力（[moss_layout_to_krea2_refine.json](workflows/moss_layout_to_krea2_refine.json)）**，成品统一走通用 `RealESRGAN_x4plus_anime_6B` 4K 超分；`PROMPTS.md` 第六节重写为全角色通用的「官方称谓 + 盲测判级」模板。
  - **晚间收尾结论**：
    - `Comfyui-K2-Editorial` 仅输出 3 个 `STRING` 且无 `purple_sister`，已改回默认关闭；删除 `Train_Krea2_Character_LoRA.ipynb`；新增通用 [anime_upscale_4k.json](workflows/anime_upscale_4k.json)；完成双本 `--no-cache-dir`、目录缓存、Kaggle 空间预算与 Colab 穿透快捷方式修复。
    - 修正工作流默认 LoRA 名为 `Krea2_Lumen.safetensors`（须配深阴影 + 明确光源逆光）。
    - 纯文字硬凑 `Purple Sister / Nepgear` 易陷色板与气质跷跷板，日常主线改为抽可复用原创角色（OC），冷门 IP 高还原留给 `Qwen 2.1 Turbo Edit`。

## 2026-12-28 — B 站 MOSS 接力原片实访沉淀与 Colab 切换
- **环境切换**：Kaggle `GPU T4 x2` 排队 2000+，临时切回 Colab（L4 24GB，[ComfyUI_Colab_Krea2_Anima.ipynb](ComfyUI_Colab_Krea2_Anima.ipynb) 三引擎默认全开、Drive 秒软链）。
- **提示词思路沉淀（去死规则、与具体 LoRA/流程解耦）**：登录后完整查看 `BV15FSGzvEth` 与 `BV1ByUYzwEK9` 的全部评论及 1080P 全屏提示词卡片，去掉具体数字比例/固定步数/词串模板后，将可长期复用的创作思路（空间与主次、人物与场景互动、光影关系、克制前景与文字层级、按通道特性灵活分工）写入 [PROMPTS.md](PROMPTS.md) 第四～五节。
- **二次元跑偏复盘**：空洞浮夸词和过度做旧写实词都易把 `MOSS` 一采拉偏；按需配合二次元风格 LoRA 与清晰的少女气质/比例描述即可。
- **香奈美（卡拉彼丘）实测与 LoRA 排查防坑**：
  - `MOSS → Krea 2` + 克制多核 LoRA（`Lumen + AURORAL + z3zz4 + Rella + NeonCrystalArt`，`euler/simple`、叠加核 `clip=0`）画自由穿搭雨夜咖啡窗，气氛、穿搭与粉白心形瞳孔均可出彩，但纯文字仍易将脸型拉成偏幼态/睡眼脸（重腮红/卧蚕/半睁眼词及过高 `AURORAL` 会加剧洗脸），且吊坠/耳坠非锚定特征；若要高还原原脸仍需参考图路线或角色 LoRA。
  - **错包避坑**：Hugging Face `mossloras/moss-image-lora-archive` 中的 `3090811_strinova-kanami-moss-卡拉彼丘-香奈美-雪夜风谣/3527949/moss_kanae_christmas.safetensors` 经查 `.safetensors` 文件头确认是错包（`moss-image-base/lora`，触发词 `kanae_christmas`，金发绿眸圣诞装，非香奈美）；Civitai 与魔搭暂无免费公开 `Krea 2 / MOSS` 版香奈美 LoRA（现有均为 `Illustrious / Noob / Anima`）。
- **Purple Sister 自训 Krea 2 LoRA 首次全流程跑通验收**：
  - **数据集（17 张 = 8 真图 + 9 扩图）**：Danbooru 实筛 6 官方 + 2 同人（`approved/`，裁净角落版权字）+ `Qwen 2.1 Turbo Edit` 3 参考图极简短指令扩图（关键发现：**禁硬描述瞳纹与写实光影**，否则掉恐怖谷；加 `slightly rounder face and shorter chin` 拉回少女比例），补齐 6 张无发饰日常换装（咖啡/雨夜/海边/天桥/图书馆纯侧脸/礼服）+ 夕阳装甲 + 三视图裁纯侧面/纯背影（`qwen_08/09`）；全英文自然语言标注解耦发饰、装甲、光影、画风，触发词 `purple sister` 与 `nepgear` 严格分离。
  - **训练实测（[Train_Krea2_PurpleSister_LoRA.ipynb](Train_Krea2_PurpleSister_LoRA.ipynb)，Colab L4 + `musubi-tuner`）**：直拉无门禁 `krea2_raw_int8_convrot.safetensors` + `--convrot_int8` + `--timestep_sampling krea2_shift` + `dim=32/alpha=16`、`adamw8bit`、`lr=1e-4`。踩坑修复：`1024` 桶 L4 跑 `12.4 s/it`（`6h+`）→ 切 **`768` 桶 + `gradient_checkpointing`（关 checkpointing 差 80MB OOM）** 提速至 **`6.85 s/it`（`1020` 步 ≈ `1h57m`）**；修复训练本 Cell 7 多写一层 `ComfyUI/` 路径导致未进 `MyDrive/ComfyUI_Data/models/loras/`。
  - **盲测验收与新坑**：
    - 裸写 `purple sister` 不写发色/瞳色会被未训 TE（`Qwen3-VL-4B`）的字面 **`purple`** 染成深紫毛+紫瞳；补回淡粉发与蓝紫→冰蓝瞳描述后 **`000024/36/48/v1`** 四档均完美出图，零发饰/白甲串味。
    - 决赛（霓虹高架桥经典甲 + 夕阳车厢叠 `Lumen 0.85`）：**`purple_sister_krea2_v1.safetensors`（1020 步）** 线条与发梢过渡最紧致稳健，选为冠军；叠强 `Lumen 0.85` 时 `0.80` 角色权重易让瞳孔偏淡白紫，后续角色建议挂 **`1.0` + `Lumen 0.65～0.75`** 并显式写深蓝紫上虹膜。
    - **前端坑**：新版 `ComfyUI_frontend` 下 `Power Lora Loader` 的 `LiteGraph.ContextMenu` 固定截断在第 14 项（吞掉后排 10 个 LoRA，含 `purple_sister` / `tekito` / `yoneyama` / `z3zz4`），后端 API 24 个全在；改用 `ComfyUI-lyw-MA-Loader` 可完整显示并运行（默认隐藏 CLIP 列，需在节点 `设置` 中开启）。
  - **v2 眼部特写精修毕业定版**：在 `v1` 权重上通过 `--network_weights` 追加 6 张 `768` 桶大头眼部特写（3 官方 + 2 无发饰 Qwen + 1 夕阳 Qwen，共 23 图，`lr=5e-5` 短训 368 步）产出 **`purple_sister_krea2_v2.safetensors`**。实测无画风咖啡窗零发饰/白甲串味、夕阳车厢（`1.0 + Lumen 0.65`）眼神明显更通透干净；`⏻` 顶部 1px 白竖杠在强逆光柔光下仍易融于高光，定版收工（超近景特写按需用 `Qwen 2.1 Edit` 补眼珠）。

## 2026-12-29 — `v2` 多核出图与 `MOSS → Krea 2` 接力踩坑复盘
- **大头短肩比例坑**：`MOSS → Krea 2` 雨夜初版误写 `petite` + `oversized jacket` 且缺景别拉远，画成 4.5～5 头身大头短肩；改成明确中远景 + 轻盈修长比例描述（及 `MOSS` 负向 `big head, chibi, squat proportions`）后身材恢复正常。
- **提示词用力过猛与站桩构图复盘**：① `MOSS` 不认识 `purple_sister_krea2_v2`，`denoise 0.40` + `AURORAL 1.10` 拉低了像度，挂自训角色 LoRA 优先纯 `Krea 2` 二采直出；② 过度微操发丝/扣子/画材/死板色值（并把 `kazutake` 压到 `0.60` 冲灰光影）反而憋死模型灵气——**长提示词应聚焦氛围、光影关系、故事瞬间与通透介质，而非像素级死命令**；③ 警惕反复套用“漂亮背景 + 人站中间看镜头”的站桩公式，动笔前必先定**镜头机位 + 正在发生的动作/故事**，画面不设写实/非写实死禁令，并保留克制多核 LoRA（叠加核 `CLIP=0`）发挥空间。
- **角色档案与 `Qwen 2.1 Edit` 补眼实测**：新增 [characters/purple_sister.md](characters/purple_sister.md) 固化官方匀称中丰身材分寸（防 `petite` 压平，删除对宽松服装版型的过度限制）；实测 **克制五核（`v2 1.00 + Lumen 0.55 + AURORAL 0.45 + z3zz4 0.30 + Rella 0.25 + Neon 0.25`，叠加核 `CLIP=0`）** 靠窗教室出图封神；实测 `Qwen 2.1 Edit` 双图补 `⏻` 瞳纹效果自然无恐怖谷，但 `resolution=1536` 会压缩 `2616×1472` 并轻微重绘全图（真要用时开 `resolution=2048`，日常仍以纯 `Krea 2` 直出为主，不搞繁琐手工合成链）。
- **发饰与新 LoRA 实测纠偏**：① 实测 `z3zz4 0.55 + coria001 0.35 + NeonCrystalArt 0.25` 偏平发灰；`Neon 0.80 + Rella 0.40`（含 `starburst`）过曝炸满廉价十字星芒；**`AURORAL-1.1 1.00 + tekito_midori 0.30`（全 `CLIP=0`）跨海白桥实测封神**，去掉悬空拎外套改左手轻扶栏杆修复支撑穿帮。② 实测 `v1` 与 `v2` 差异不大，维持 `v2` 主力；复杂原版发饰直出反复崩坏（含 `mechanical` 画成 3D 金属件、小图糊成异物），林荫石廊又因过度纤细与强柔光导致惨白干瘪，最终收敛为：**发型与发饰随画面自由搭配，复杂原版发饰直接省去或换简单小配件**，并写清景别、自然头身比、健康气色与清晰瞳仁高光（精确还原原版发饰或 `⏻` 瞳纹走 `Qwen 2.1 Edit`，`resolution=2048`）。③ 精简重写 `AGENTS.md`、`PROMPTS.md` 与 `characters/purple_sister.md`，移除死行数限制并清理重复补丁。
