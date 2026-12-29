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

## 二、Krea 2 LoRA 实测坐标（`Power Lora Loader` 面板一键切换）

| LoRA 组合 | 推荐权重 / 触发词 | 实测画风评价 |
| :--- | :--- | :--- |
| **`Krea2_Lumen.safetensors`** | `0.80～0.95`（无触发词） | **实测通过**：开箱即用，**必须写清深阴影（deep shadows）+ 明确逆光/光源**才能出电影级光影；工作流默认名已从旧 `Lumen_Krea2_v1.0` 修正 |
| **`AURORAL-1.1` + `Krea2Rella`** | `AURORAL 1.0～1.5`（**`clip=0`**）+ `Rella 0.40～0.50`（建议 `clip=0`，无触发词） | **实测通过**（Kaggle T4 `2616×1472`）：暖金逆光柔晕 + 冷白通透发丝；提示词含 `cel shading` 偏纯二次元、`matte skin` 降油光 |
| **`克制五核`（`Lumen + AURORAL + z3zz4 + Rella + Neon`）** | `Lumen 0.55 + AURORAL 0.45 + z3zz4 0.30 + Rella 0.25 + Neon 0.25`（叠加核全 **`clip=0`**，`euler/simple`） | **实测封神**（`2616×1472`，叠 `purple_sister_krea2_v2 1.00`）：比 F4 六核更干净通透、不发糙，光影斑驳、织物发丝与空气感极强 |
| **`AURORAL-1.1` + `tekito_midori`** | `AURORAL 1.00 + tekito_midori 0.30`（全 **`clip=0`**，`euler/simple`） | **实测封神**（`2616×1472`，叠 `purple_sister_krea2_v2 1.00`）：跨海白桥海天逆光、风感、衣服褶皱蓝白透光与通透肤色极惊艳，无炸星芒（注：原版发饰禁带 `mechanical` 词） |
| `z3zz4 + coria001 + NeonCrystalArt`（无 `Lumen/AURORAL/Rella`） | `0.55 + 0.35 + 0.25`（叠加核全 `clip=0`） | ❌ **实测发灰偏平**：整体偏老式 galgame 平涂、无眼前一亮感 |
| `NeonCrystalArt 0.80 + Krea2Rella 0.40`（含 `starburst / iridescent`） | `0.80 + 0.40`（全 `clip=0`） | ❌ **实测过曝炸星芒**：高权重 `Neon` + 星芒词把海面/天空贴满廉价大十字闪光，衣服泛白糊斑、眼瞳被洗淡；`Neon` 仅适合低权重辅助 |
| **各 LoRA 官方推荐用法备忘**（不限制自由搭配，但按脾气给权重） | `NeonCrystalArt`：`0.7～1.0`（最优 `0.8`，需 `global illumination / starburst glints / iridescent / clean color gradients` 语境）；`Krea2Rella`：单 `0.6～0.8` / 叠 `0.4`（`CLIP=0`）；`AURORAL-1.1`：`1.0～1.5`（`CLIP=0`）；`yoneyama-mai`：`0.6～0.8`；`tekito_midori`：`0.7～1.0`；`z3zz4`：`0.6～0.9`；`coria001`：`0.6～0.8` | 查证自 Civitai / HF / 社区原帖；混叠时按目标主次给足主核权重，避免随便全撒 `0.2～0.3` 导致谁也起不来 |
| `Krea_2_in_real`（混叠 `masterpieces-v51` / 单核 `0.90`） | `0.75 + 0.45` 或单核 `0.90`（`Kani2reR`） | ❌ **未达预期**：人物本体（脸型/五官/灵气）与精致度偏平，易出现倒影穿帮/手部问题或平光模板感 |
| `kazutake-hazano_k2_v1` + `masterpieces-v51` | `0.85` + `0.45`（`masterpiece, very aesthetic, 4x0style`） | **纯正 2D 日系**，偏手绘水彩轻小说风，精致度仍逊 `Lumen` |
| `NIJISIS_krea2_V_2` + `masterpieces-v51` | `0.80` + `0.60`（`masterpiece, very aesthetic, NijiSIS`） | **画质极高但偏 2.5D 奇幻页游厚涂**，不适合纯 2D 日系二次元 |
| `F4 六核`（`Lumen + tekito_midori + z3zz4 + coria + yoneyama + Neon`） | 总权重 `2.22` + `er_sde` | ❌ **过拟合发糙**：碎笔触/硬草线让画面显脏（单核官方参考：`yoneyama 0.4～0.8`、`z3zz4 0.6～0.9`、`coria 0.6～0.8`、`NeonCrystalArt 0.7～1.0`，叠加时建议 `clip=0`） |

---

## 三、核心直用模板（Krea 2 均零否定词）

### 1. Krea 2 · 电影感氛围壁纸（`16:9 / 1.20 MP → 2616×1472`，`Lumen` 或 `AURORAL+Rella`）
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

- **空间与主次**：先想清楚画面的视觉重心在哪、留白留给谁；复杂构图可以靠分区描述或坐标约束帮模型稳住布局，日常构图直接描述景别、视角与前后层次即可。
- **常识逻辑自检**：写完词先过一遍现实合理性——道具是否真会出现在该场景、人物支撑点与肢体落位是否自洽，避免出低级穿帮。
- **发散创作与新鲜切口**：先确定当次想表达的情绪、画面感与光影基调，再匹配构图与 LoRA；每轮反馈用于激发新方向而非层层收窄限制。构思枯竭或感觉平庸时，主动查阅 Pixivision、动画分镜或原作细节获取具体视觉切口，保持轻盈开放。
- **人物融进场景（拒绝“背景+站桩摆拍”）**：动笔前先想清两件事——**① 镜头机位从哪拍 ② 此刻正在发生什么小故事**。让人物与周围物件、光影和环境产生真实的物理互动与动势，而非铺个漂亮背景让人站中间看镜头。
- **头身比与气色**：写清景别与自然头身比，交代健康肤色与清晰瞳仁高光；服装版型自由选择。
- **长提示词用对地方（不微操死规则）**：长文应用来描绘**情绪氛围、故事瞬间、动作与环境的呼吸互动、主光暗部、透光层次与情绪留白**，而不是锁死每一根碎发、每一颗扣子、画材材质和死板色值（微操越细越憋死模型与多核 LoRA 的灵气）。
- **克制宏大与发光堆料（防强 AI 感）**：默认优先**克制、自然、有生活实感**的日常与中近景叙事，避免动辄堆砌悬浮光效、夸张尘埃光柱、宏大史诗背景等虚浮元素；史诗/奇幻宏大场面仅作为明确提出的特殊需求按需使用。
- **画面协调优先（不设死禁令）**：无论偏手绘 2D 还是通透电影光影，关键是**人物与背景的光影、色温与空气感融为一体**，避免“动漫贴照片”的割裂感与低质油腻页游感。
- **按通道特性分工**：不同模型和采样阶段的脾气不同——有的擅长老老实实执行构图与文字，有的擅长拉高氛围与二次元美学；接力顺序谁先谁后、长文还是短词、单核还是克制多核（叠加核 `CLIP=0`），都按当次目标灵活搭配。**挂自训角色 LoRA 时默认优先纯 `Krea 2` 二采直出**（脸最像、速度最快）；仅在超复杂分区布局或强文字排版时再开 `MOSS → Krea 2`。

---

## 五、B 站核心参考库（已去追踪参数，源自实访抓页）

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

## 六、角色写法要点与自训角色 LoRA 配方

- **角色写法**：**官方角色名 + 作品名仅作增强项，角色本身的正常外貌描述不可省略**（`Krea 2 Turbo` `CFG 1.0` 正向禁写 `no xxx`）。
- **造型与发饰**：服装、发型与发饰随画面自由搭配；复杂易崩的原版发饰直接省去或换用简单小配件。
- **颜色词触发坑（实测！）**：未训练 Text Encoder（`Qwen3-VL-4B`）的角色 LoRA，**只要触发词本身带颜色词（例如 `purple sister` 里的 `purple`），裸写触发词会被基础模型当成字面颜色指令直接染成深紫发/紫瞳**——**必须把真实发色与瞳色写回正向词**。
- **角色 LoRA 权重建议**：`dim=32 / alpha=16` 训练出的 LoRA 等效缩放为 `0.5×`，验证无过拟合后**单跑 `0.85～1.0`、叠强画风时建议角色挂 `1.0` 并略降 `Lumen`（`0.65～0.75`）**；逆光强光影场景把瞳色写实成 `dark deep blue-violet upper irises fading to bright ice cyan with glowing power-symbol pupils`，防止强柔光把眼珠洗成淡白紫。
- **自训角色专属档案（按角色独立建档，避免混写）**：
  - **[Purple Sister 档案](characters/purple_sister.md)**：`purple_sister_krea2_v2.safetensors`（`447.6 MB`）、官方匀称中丰身材分寸、可变造型原则、字面色词染紫坑、已实测五核/双核/单核权重与常用词块。
- **看图验收**：Google Drive 网页预览为压缩缩略图，确认 `4K` 清晰度需下载原图查看。

### 下一步
1. 清理云盘 `MyDrive/ComfyUI_Data/models/loras/` 中旧中间档（仅留 **`purple_sister_krea2_v2.safetensors`**，删掉 `v1*` 与 `v2-0000*` 可省 ~3 GB）。
2. 用 `purple_sister_krea2_v2.safetensors`（`1.0` + `Lumen 0.65～0.75` 或 `AURORAL+Rella`）多场景出图，满意成品走 [anime_upscale_4k.json](workflows/anime_upscale_4k.json)。
3. 下次开机在 ComfyUI 保存一次 `anime_upscale_4k.json` 同步云盘，并核对第 3 步日志里 `Krea2_Lumen.safetensors` 体积。
