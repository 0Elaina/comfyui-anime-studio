# 现役二次元提示词与配方速查（精简实测版）

> 只保留**已实测验证/已就绪**的现役配置。一律默认 **`2K`（二阶段 `1.2 MP × 1.75` ≈ `2616×1472` / `1600×2408`）**，禁止硬直出 `4K`。

---

## 一、三引擎参数总表

| 引擎 | 工作流 | 推荐参数 | 备注 |
| :--- | :--- | :--- | :--- |
| **Krea 2 Turbo Int8**（主力） | `workflows/krea2_int8_f4_2stage.json` | 一采 `10步 euler/simple` → `bicubic 1.75×` → 二采 `start_at_step=8/12 euler/simple` → `VAEDecodeTiled 512/64` | **`CFG 1.0` 正向禁写 `no xxx`**；`euler` 比 `er_sde` 更干净丝滑 |
| **MOSS-Image SFT BF16**（海报） | `image_moss_image_t2i.json` | `25 steps · CFG 2.5 · er_sde + simple · SLG=False` | `2.0 MP`（16 倍数），负向留官方默认 |
| **Qwen 2.1 Turbo Edit BF16**（编辑） | `image_qwen_image_2_1_turbo_image_edit.json` | 模板默认（`euler · CFG 1.0`） | 用 `<image1>` `<image2>` 指代图；三视图开 `custom_size` 设 `16:9 / 2.0 MP` |
| **4K 成品超分**（后处理） | `anime_upscale_4k.json` | `LoadImage` → `RealESRGAN_x4plus_anime_6B.pth` → `ImageScale (lanczos, 3840×2160)` → `SaveImage` | 抽卡满意后再单跑，T4/L4 几秒～十几秒完成，先 4× 再缩回 4K 更锐利 |

---

## 二、Krea 2 LoRA 真实规格与实测坐标

> **核验结论（2026-12-29 文件头全量扫描）**：云盘全部 28 个 `.safetensors` 均为 **`te_keys = 0`（纯 DiT 权重，无 Text Encoder 权重）**。**不设死 LoRA 数量上限**——按画面目标参考社区与作者实测用法灵活搭配：画风核与单角色核互补，双角色同框避免直接平叠（可改用区域节点如 `Krea2-Multi-Character-Lora-Node-w-bounding-box`）；`Turbo` 上权重过重时下调风格核至 `0.5～0.7`，也可尝试分步调度（前几步画风定构图光影、后几步角色保脸）。五款常用画风 LoRA 的官方原页一手摘录见 [references/krea2_style_loras.md](references/krea2_style_loras.md)（未实测组合标**待测**）。

### 2.1 云盘现役 LoRA 文件头规格速查

| 文件名（简） | 训练器 / 结构 | `dim / alpha` | 已知触发词 / 标注语境 | 官方推荐权重 |
| :--- | :--- | :--- | :--- | :--- |
| `Lumen_Krea2_v1.1` | `ai-toolkit` (`512`)（`v1.0` 扫描） | `32 / 默认`（`v1.1` 待核） | 无触发词；自然语言写清光源与一亮一暗对比（`v1.1` 原页待核） | 单 `1.0` / 叠 `0.6～0.8`（待测） |
| `AURORAL-1.3`（极光旧梦） | `wangyunf/AURORAL-Nostalgia-v1.3` | `128 / 默认` | 无触发词；修复服饰与阴阳脸，`euler/simple` | 单 `1.0～1.5` |
| `Krea2Rella_c1-st8000` | 魔搭 `shijingyuan0186/Krea2Rella` (`528`) | `32 / 默认` | `DiffSynth-Studio` 基于 `Krea-2-Turbo`，`69` 图 / `8000` 步，无头内 `trigger_word` | `0.7～1.0`（叠用可降） |
| `tekito_midori_k2_c1-st6000` | 魔搭 `storyaura/tekito_midori_k2` (`528`) | `32 / 默认` | `6000` 步，无头内 `trigger_word`（常用 `@tekito_midori`） | `0.7～1.0` |
| `z3zz4-k2-5_c1-st6000` | 魔搭 `storyaura/z3zz4-k2-5` (`528`) | `32 / 默认` | `6000` 步，无头内 `trigger_word`（常用 `@z3zz4`） | `0.6～0.9` |
| `coria001` | `fizgig.krea2` (`792`) | `16 / 16` | 文件头样本为 **Danbooru tag**（`1girl,solo,...`） | `0.6～0.8` |
| `yoneyama-mai-epoch-10` | `ai-toolkit` (`512`) | `32 / 32` | `yoneyama mai`；英文自然语言长句 | `0.5～1.0` |
| `NeonCrystalArt` | 魔搭 `zhouwenbin1994/Krea2_AnimeColor_NeonCrystalArt` (`528`) | `32 / 默认` | **`trigger_word: 'jingti'`**（`10000` 步，霓虹/水晶透光/星芒折射） | `0.7～1.0`（叠时低权重） |
| `kazutake-hazano_k2_v1` | `lycoris.kohya` (`792`) | `32 / 32` | `4x0style`（偏水彩轻小说感） | `0.85` |
| `NIJISIS_krea2_V_2` | `ai-toolkit` (`512`) | `64 / 32` | `NijiSIS`（偏 2.5D 奇幻页游厚涂） | `0.80` |
| `BArtstyle-KREA2-V2-1024` | `networks.lora_krea2` | `64 / 64` | `blue archive game cg style` | 已实测：`0.85` + 触发词会生成光环并整体 BA 化，不宜作原创主力 |
| `Strinova_All_in_One` | `fizgig.krea2` (`792`) | `128 / 128` | 自然语言 + 裸英文名（24 人混包，不降权重） | `1.00` |
| `elaina_v1` | `ai-toolkit` (`512`) | `32 / 32` | `Elaina`（已实测：叠画风核光影融合正常） | `1.0` |
| `Krea2Void_c1-st8000` | `RunningHubAI` 公开镜像 | 待核 | 无头内 `trigger_word`（`235 MB` 免费无门禁，[HF](https://huggingface.co/RunningHubAI/rh-krea2-void-style-lora)） | `0.60`（待单独深测） |
| `krea2_wlop_v1_000006000` | `RunningHubAI` 公开镜像 | 待核 | 无触发词，水彩幻想油画风格（`229 MB` 免费无门禁，[HF](https://huggingface.co/RunningHubAI/rh-krea2-wlop-lora)） | `0.45`（待单独深测） |

### 2.2 可靠基线（其余组合待重新探索）

| LoRA | 官方用法 / 推荐权重 | 说明 |
| :--- | :--- | :--- |
| **`Lumen_Krea2_v1.1.safetensors`** | 单挂 `0.80～1.00` 或叠 `Krea2Rella 0.70 + Lumen 0.50`（无触发词） | 定位为**逆光高饱和二次元人像**（B 站贝果Official 发布页）；`Krea2Rella 0.70 + Lumen 0.50` 双核已实测出图较干净顺滑，Civitai 原页文件头与权重待核 |
| **`AURORAL-1.3`（极光旧梦）** | 单挂 `1.00～1.50` 或叠 `Krea2Rella 0.60 + AURORAL-1.3 0.90`（**`clip=0`**，`euler/simple`，无触发词） | 免费版（2026-12-23 开放，修复服饰与阴阳脸，画面更整洁干净：[GitHub Release](https://github.com/AURORAL793/AURORAL-Nostalgia-v1.3/releases/tag/v1.3) · [本地摘录](references/auroral_v1.3.md)）；优势在于干净锐利的材质与干脆的明暗硬阴影；叠 `Krea2Rella` 已实测可用（光影气质与 `Rella+Lumen` 相近） |

> **本轮多核实测结论（2027-01-01，以工作流节点 `21` 分组为准）**：
> - `② 辞雪四核`（`z3zz4 + Rella + wlop + yoneyama-mai`）：`wlop + yoneyama-mai` 绘画感偏强，易将圆润少女脸拉尖显熟。
> - `③ Void + tekito + z3zz4 + Lumen` 与 `④ F1 四核`（含 `tekito + z3zz4 + Lumen`）：白面、肌肤与玻璃易固定出现斜向干刷笔触，暂不作主力。
> - `⑥ BArtstyle V2`（`0.85` + 触发词）：强制生成光环并整体 BA 化，仅留 `0.45` 低权重备用。
> - 其余画风 LoRA（`kazutake` / `F4` 等）仍按 2.1 文件头规格与作者用法按需探索。

---

## 三、核心直用模板（Krea 2 均零否定词）

### 1. Krea 2 · 电影感氛围壁纸（`16:9 / 1.20 MP → 2616×1472`，`Lumen` 或 `AURORAL-1.3`）
```text
Wide cinematic anime illustration of a slender silver-haired girl seated beside the window of a vintage wooden train carriage during golden hour, reading an open hardcover book. Delicate fine lineart, soft translucent eyelashes, flowing pale hair with stray strands glowing in warm sunset sunlight. Outside the window, sunlit green hills blur softly with motion. Deep nostalgic shadows inside the carriage contrasted against luminous amber window light, rich painterly anime detail, calm poetic atmosphere, shallow depth of field.
```

### 2. Krea 2 · 纯正 2D 日系青春海街（`16:9 / 1.20 MP → 2616×1472`，`kazutake`）
```text
masterpiece, very aesthetic, 4x0style, wide 2D Japanese TV anime screenshot of a lively teenage girl with short chestnut-brown bob hair and a yellow hairclip standing beside a striped railway crossing barrier on a sunlit coastal town hill, turning toward the viewer with a bright natural smile as a crisp sea breeze lifts her hair and skirt. Clear amber-brown anime eyes with sharp dark upper eyelashes and bright white catchlights, delicate fine colored lineart, clean smooth cel-shaded anime coloring with cool sky-blue shadows. She wears a neat white short-sleeve sailor uniform with a navy collar and red scarf tie, holding the strap of a worn navy leather school bag over one shoulder. Behind her, a sleek green-and-cream coastal train passes along the tracks in front of sparkling turquoise ocean water, sunlit concrete rooftops, utility poles, and towering crisp cumulus clouds in a brilliant azure summer sky, clean airy modern Japanese animation aesthetic, subtle depth of field.
```

### 3. MOSS-Image · 中英文波普文字海报（`16:9 / 2.0 MP`，文字用双引号括起）
```text
Vibrant Japanese anime pop-art magazine poster illustration, crisp clean cel-shaded linework and bright pastel colors. Centered slightly to the left, a cheerful turquoise twin-tailed anime girl winking with a radiant smile, wearing a pastel yellow cropped cardigan over a pleated denim skirt, colorful hair clips, and pink-and-white headphones around her neck. She holds a sparkling melon cream soda glass in one hand and makes a peace sign with the other. Bright sky-blue and pastel rainbow striped background with floating strawberries, lemon slices, stars, and musical notes. Bold graphic typography layout: top left pink rounded badge reading "HAPPY POP TIME!", large playful pastel-pink and turquoise main title on the right reading "SUGAR\nMELODY!", neat smaller subtext at bottom left reading "SUMMER POP ILLUSTRATION SPECIAL". Clean graphic design composition, crisp anime finish.
```

### 4. Qwen 2.1 Edit · 立绘 → 三视图 / 换装 / 视频关键帧（抠图直接打开 `background_removal` 模板）
- **三视图（`<image1>` 立绘，`custom_size=True`，`16:9 / 2.0 MP`）**：
```text
Create a clean Japanese anime character turnaround reference sheet based on the character in <image1>, arranged horizontally on a pure white background with three equal-height full-body views side by side: front view on the left, side profile view in the center, and full back view on the right. Strictly preserve her exact face, eyes, hairstyle, hair color, accessories, outfit details, proportions, and modern anime lineart style from <image1>. Show the back hair structure and rear clothing folds clearly. Even neutral studio lighting, crisp clean lines.
```
- **双图保脸换装（`<image1>` 角色，`<image2>` 服装参考，`custom_size=False`）**：
```text
Change the outfit of the anime girl in <image1> to the exact clothing design, colors, and accessories shown in <image2>. Strictly keep her face, eye color, expression, hairstyle, body proportions, pose, background, and modern Japanese anime art style from <image1> completely unchanged. Seamless natural fabric folds and lighting consistent with <image1>.
```
- **同角色视频关键帧（`<image1>` 三视图/立绘，`custom_size=True`，`16:9` 或 `9:16`）**：
```text
Cinematic Japanese anime film keyframe of the exact same girl from <image1>, framed from the chest up beside a sunlit wooden window looking slightly upward with a startled conflicted expression and slightly parted lips. Strictly preserve her exact face, hair color, hairstyle, accessories, outfit, and modern anime lineart style from <image1>. Bright afternoon sunlight casting soft luminous shadows across her face and collarbone, shallow depth of field.
```

---

## 四、提示词与接力创作思路（不绑死模型 / LoRA / 写法）

> **前提**：模型、接力顺序、LoRA、提示词结构各自独立，按当次想要的画面随时调整，不套固定模板。

- **直接学成熟写法**：优先参照 `references/`（含 Krea 2 官方规范 [references/krea2_official_prompting.md](references/krea2_official_prompting.md)）与第三节实测模板的构图、留白、光影与笔触，少自己硬套限制或堆浮夸特效。
- **常识逻辑自检**：写完词核对机位与视线、支撑与手部动作、主光方向与遮挡后的明暗冷暖是否自洽。
- **风格词按 LoRA 类型给**：单一画风 LoRA 少塞冗余媒介修饰；双风格光影 LoRA 按需写清媒介方向与光影质感。
- **按通道特性分工**：挂 Krea 2 角色 LoRA 优先纯 `Krea 2` 二采直出；超复杂分区布局或强文字排版再开 `MOSS → Krea 2`。
- **插画创作四要素**：
  - **表达**：每张图先确定情绪、氛围或瞬间。
  - **构图**：保持留白与焦点清晰，画面人数、互动与景别随世界逻辑自然展开，连续出图主动拉开构图类型与色温变化。
  - **人物**：稳住外貌锚点，参考图只取所需维度；身材比例与气质随角色独立设定（保持匀称有魅力的二次元美少女完成度），眼睛明确睁开保留清晰瞳仁与高光。
  - **服装与动作**：按 [references/character_design_methodology.md](references/character_design_methodology.md) 从角色主题、剪影、70:25:5 配色、疏密与反差节奏整体推演，动作受力与接触关系自洽。
- **Krea 2 与工作流要点**：
  - **`Krea2_Lumen`**：`v1.1` 定位为逆光高饱和二次元人像，写清光源方向与明暗对比即可，不为迁就 LoRA 刻意造景或硬塞材质道具。
  - **核查事实**：`Lumen` 叠 `tekito_midori + z3zz4` 易出斜向干刷噪点；`workflows/krea2_int8_f4_2stage.json` 一采节点 `9` 已存盘为 `10 步 euler/simple`；`MOSS → Krea 2` 低重绘幅度会弱化 `Lumen` 光影。

---

## 五、B 站核心参考库（已去追踪参数，源自实访抓页）

> 一手原文与参数本地存档：[references/bilibili_prompts.md](references/bilibili_prompts.md)（已抓取 `BV1unC1zBEtd`、`BV1ByUYzwEK9`、`BV15FSGzvEth`；已部分抓取 `BV1ujUkzGEaG`、`BV1FLmZzNEhg`）。

| BV 号 | 标题 / UP 主 | 关键配方与工作流要点 |
| :--- | :--- | :--- |
| [BV15FSGzvEth](https://www.bilibili.com/video/BV15FSGzvEth/) | 【提示词分享】相比于krea2遥遥领先的moss提示词！ / 辞雪沐春 | **双向接力与分区布局思路**：展示过 `Krea 2 → MOSS` 与 `MOSS → Krea 2` 两种方向；用分区坐标约束稳住背景、人物与排版字，光影强调主光方向与明暗层次 |
| [BV1ujUkzGEaG](https://www.bilibili.com/video/BV1ujUkzGEaG/) | 12G显存12步直出1080p！Krea 2 LoRA配方全公开 / 汐光与星汐 | `1920×1088` 原生直出、`12步 · CFG 1.0 · er_sde+simple`；**F4 六核**（`Lumen 0.70 + tekito 0.42 + z3zz4 0.38 + coria 0.28 + yoneyama 0.22 + Neon 0.22`）与 **F1 四核**（`Lumen 0.75 + tekito 0.40 + z3zz4 0.35 + Neon 0.28`）；**提示词要加通透光影元素**（彩绘玻璃/蕾丝薄纱/水晶折射/丁达尔逆光/水光） |
| [BV1unC1zBEtd](https://www.bilibili.com/video/BV1unC1zBEtd/) | 【Krea 2】原来二次元还能这么画？ / 辞雪沐春 | **`Krea 2` 一次单采生成、无后期处理**，参考其长短提示词分段写法 |
| [BV1ByUYzwEK9](https://www.bilibili.com/video/BV1ByUYzwEK9/) | 这哪是写词，分明是在写小说 / 辞雪沐春 | **分层构图与互动思路**：从场景生发自然动作与中景动态，克制前景遮挡，把独立文字层放在人物后方拉开层次（注：评论称由 MOSS 跑出，片内参数卡片标注 Krea 2） |
| [BV1FLmZzNEhg](https://www.bilibili.com/video/BV1FLmZzNEhg/) | Krea2配方大合集来啦！！ / 库不空_ | 多套实测搭配（原图含元数据在视频简介夸克网盘）；冷门角色需挂角色 LoRA |
| [BV1mMxY6TEnH](https://www.bilibili.com/video/BV1mMxY6TEnH/) | 【ComfyUI】Krea2二次元图片部署教程 / 等我去洗个澡 | `anime in real` / `NIJISIS` / `Kazutake` / `masterpiece` 四 LoRA 来源（简介与置顶评论） |
| [BV1YXs26SEVd](https://www.bilibili.com/video/BV1YXs26SEVd/) | `[krea2_动态壁纸]WHITEFIELD ASCENT` / 鉴定网络热门幼刀 | `Krea 2` + `MiniMaxh3` 平面设计感壁纸（评论提及 `rella` + `min` 风格感） |

---

## 六、角色写法要点与角色 LoRA 配方

- **角色写法**：**官方角色名 + 作品名仅作增强项，角色本身的正常外貌描述不可省略**（`Krea 2 Turbo` `CFG 1.0` 正向禁写 `no xxx`）。
- **颜色词触发前提**：仅当角色 LoRA 未训练 Text Encoder（`Qwen3-VL-4B`）且触发词本身带颜色词时，必须显式写回真实发色与瞳色，避免被底模当成字面颜色指令。
- **已入盘第三方 Krea 2 角色 LoRA**：
  - **`Strinova_All_in_One.safetensors`**（《卡拉彼丘》24 人整合包，[`civitai 3039921`](https://civitai.com/models/3039921/strinova-all-in-onekrea2)，`fizgig.krea2 / dim=128 / alpha=128 / te_keys=0`，`bf16 / 938.62 MB`，免费非抢先）：香奈美设定见 [characters/kanami.md](characters/kanami.md)，用 **`ComfyUI-lyw-MA-Loader`** 加载。
  - **`elaina_v1.safetensors`**（《魔女之旅》伊蕾娜，[`civitai 2994300`](https://civitai.com/models/2994300/krea2elaina-majo-no-tabitabi?modelVersionId=3395764)，`ai-toolkit / dim=32 / alpha=32 / te_keys=0`，`bf16 / 228.59 MB`，免费非抢先，**已实测**）：真实触发词 **`Elaina`**，推荐权重 **`1.0`**（原页触发词含拼写 `classical custome`，换装时仅留 `Elaina` + 正常外貌描写即可）；同提示词四组对照下（叠 `AURORAL-1.1 + tekito_midori`）光影自然融合、无爆白与彩虹炫光。
- **文件头 `te_keys` 事实**：云盘全部 28 个 `.safetensors` 均为 `te_keys = 0`（无 Text Encoder 权重），实际加载时重点调 `strength_model`。
- **角色档案索引（按角色独立建档，避免混写）**：
  - **[原创天蓝发少女档案](characters/oc_sky_blue.md)**（暂未定名，纯提示词 + `Krea2Rella 0.70 + Lumen_Krea2_v1.1 0.50` 已实测）
  - **[Kanami / 香奈美档案](characters/kanami.md)**（已按官方设定图核实）
  - **[Nepgear 档案](characters/nepgear.md)**（定版 **`nepgear_krea2_v2.safetensors`**，单挂 `1.00` 已验收；因叠画风 LoRA 易爆白炫光与光影割裂，当前建议不带画风 LoRA 靠强提示词直出）
  - **[Purple Sister 档案](characters/purple_sister.md)**（避开中近景及人物画面占比过大的构图，防比例失调）
- **看图验收**：Google Drive 网页预览为压缩缩略图，确认 `4K` 清晰度需下载原图查看。

### 下一步
1. `nepgear_krea2_v2` 后续优先不挂画风 LoRA、靠详尽正向提示词直出精致插画；`elaina_v1` 已确认可正常叠画风核出图，可继续按需扩充题材。
2. 按需补抓 [references/bilibili_prompts.md](references/bilibili_prompts.md) 中其余待抓/部分抓取的 B 站视频。
3. 下次开机在 ComfyUI 保存一次 `anime_upscale_4k.json` 同步云盘，并核对 `Lumen_Krea2_v1.1.safetensors` 的文件头与体积。
