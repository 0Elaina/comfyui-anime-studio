# 现役二次元提示词与配方速查（精简实测版）

> 只保留**已实测验证/已就绪**的现役配置。一律默认 **`2K`（二阶段 `1.2 MP × 1.75` ≈ `2616×1472` / `1600×2408`）**，禁止硬直出 `4K`。

---

## 一、三引擎参数总表

| 引擎 | 工作流 | 推荐参数 | 备注 |
| :--- | :--- | :--- | :--- |
| **Krea 2 Turbo Int8**（主力） | `workflows/krea2_int8_f4_2stage.json` | 一采 `10步 euler/simple` → `bicubic 1.75×` → 二采 `start_at_step=8/12 euler/simple` → `VAEDecodeTiled 512/64` | **`CFG 1.0` 正向禁写 `no xxx`**；`euler` 比 `er_sde` 更干净丝滑 |
| **MOSS-Image SFT BF16**（海报） | `image_moss_image_t2i.json` | `25 steps · CFG 2.5 · er_sde + simple · SLG=False` | `2.0 MP`（16 倍数），负向留官方默认 |
| **Qwen 2.1 Turbo Edit BF16**（编辑） | `image_qwen_image_2_1_turbo_image_edit.json` | 模板默认（`euler · CFG 1.0`） | 用 `<image1>` `<image2>` 指代图；三视图开 `custom_size` 设 `16:9 / 2.0 MP` |

---

## 二、Krea 2 LoRA 实测坐标（`Power Lora Loader` 面板一键切换）

| LoRA 组合 | 推荐权重 / 触发词 | 实测画风评价 |
| :--- | :--- | :--- |
| **`Lumen v1.0`** | `0.75～0.85`（无触发词） | **当前综合第一名**：开箱即用，现代二次元脸型/发丝/衣料与电影光影最稳 |
| **`AURORAL-1.1` + `Krea2Rella`**（待测） | `AURORAL 1.0～1.15`（**`clip=0`**）+ `Rella 0.40` | `ai-image-studio` 公开成名配方（暖金逆光柔晕 + 冷白通透发丝） |
| **`Krea_2_in_real` + `masterpieces-v51`**（待测） | `0.75` + `0.45`（`masterpiece, very aesthetic, Kani2reR`） | 二次元角色融真实光影，最接近 `Lumen` 路数 |
| `kazutake-hazano_k2_v1` + `masterpieces-v51` | `0.85` + `0.45`（`masterpiece, very aesthetic, 4x0style`） | **纯正 2D 日系**，偏手绘水彩轻小说风，精致度仍逊 `Lumen` |
| `NIJISIS_krea2_V_2` + `masterpieces-v51` | `0.80` + `0.60`（`masterpiece, very aesthetic, NijiSIS`） | **画质极高但偏 2.5D 奇幻页游厚涂**，不适合纯 2D 日系二次元 |
| `F4 六核`（`Lumen + tekito_midori + z3zz4 + coria + yoneyama + Neon`） | 总权重 `2.22` + `er_sde` | ❌ **过拟合发糙**：碎笔触/硬草线让画面显脏，不推荐日常照搬 |

---

## 三、核心直用模板（Krea 2 均零否定词）

### 1. Krea 2 · 电影感氛围壁纸（`16:9 / 1.20 MP → 2616×1472`，`Lumen` 或 `AURORAL+Rella`）
```text
Wide cinematic anime illustration of a slender silver-haired girl seated beside the window of a vintage wooden train carriage during golden hour, reading an open hardcover book. Delicate fine lineart, soft translucent eyelashes, flowing pale hair with stray strands glowing in warm sunset sunlight. Outside the window, sunlit green hills blur softly with motion while her gentle reflection appears on the glass. Deep nostalgic shadows inside the carriage contrasted against luminous amber window light, rich painterly anime detail, calm poetic atmosphere, shallow depth of field.
```

### 2. Krea 2 · 纯正 2D 日系青春海街（`16:9 / 1.20 MP → 2616×1472`，`kazutake` 或 `Krea_2_in_real`）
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
