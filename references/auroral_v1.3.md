# AURORAL-Nostalgia-v1.3（极光旧梦）官方一手资料摘录

> 抓取日期：`2026-12-30`（由浏览器读取 [Release v1.3](https://github.com/AURORAL793/AURORAL-Nostalgia-v1.3/releases/tag/v1.3)、仓库 `README.md` / `README.en.md` 及关联主仓 [`AURORAL793/AURORAL-Nostalgia`](https://github.com/AURORAL793/AURORAL-Nostalgia) 的 `docs/prompt-guide.md`、`docs/install.md`、`docs/faq.md` 整理）。

---

## 一、Release v1.3 与四档权重

- **发布标题**：`v1.3 — AURORAL Nostalgia`（`2026-12-23` 起免费开放下载，commit `65f8ccc`）
- **文件档位（只加载一个，不要叠加）**：
  - `r128（完整，推荐）`：`krea2_auroraNostalgia-AURORAL-1.3.safetensors`（`872 MB`）
  - `r64`：`krea2_auroraNostalgia-AURORAL-1.3_r64.safetensors`（`436 MB`）
  - `r32`：`krea2_auroraNostalgia-AURORAL-1.3_r32.safetensors`（`218 MB`）
  - `r16`：`krea2_auroraNostalgia-AURORAL-1.3_r16.safetensors`（`109 MB`）
- **v1.3 修复与说明**：
  - 修复服饰缺陷：服装结构与细节更准确。
  - 修复阴阳脸缺陷：面部光影更均匀，不再出现半脸阴影 / 分界不均。
  - 提升画面质感：画面更有秩序、更整洁干净。
  - 原文说明：阴阳脸 / 面部光影分界不均等问题，主要由基础模型（Krea 2 底模）本身的特性引起，并非本 LoRA 造成；v1.3 已针对这类问题做了缓解与优化。

---

## 二、官方 Krea 2 基础用法

- **底模**：`Krea 2 Turbo` `krea2_turbo_nvfp4`（或任意 Krea 2 底模）
- **文本编码器**：`qwen3vl_4b`（`type=krea2`）；**VAE**：`qwen_image_vae`
- **LoRA 节点**：`LoraLoaderModelOnly`，`strength_model = 1.0`（`1.0–1.5` 区间微调）
- **采样器**：`euler / simple / 10 步 / CFG 1.0 / 短边 1024`
- **负向提示词**：默认留空
- **提示词**：六段式长段落（`主体 → 镜头 → 光线 → 背景 → 色调 → 风格`）；不写触发词也能出图

---

## 三、六段式提示词指南（`docs/prompt-guide.md` 原文要点）

> 极光旧梦是「长段落驱动」型 LoRA：写得越像一段具体的画面描述，它发力越稳；堆砌风格 tag 反而会稀释它。

六段结构（顺序不要乱）：
1. **① 主体**（人数、发色 / 发饰、服装、配饰、道具、表情、眼神）：`1 girl, long messy white hair with dark blue inner streaks, white collared shirt with red bowtie, serene expression, soft blue eyes`
2. **② 镜头**（景别 + 角度 + 焦段感）：`close-up portrait, slight low angle, shallow depth of field`
3. **③ 光线**（正面柔光 + 轮廓光）：`soft even frontal face lighting, rim lighting on hair`
4. **④ 背景**（环境元素、远近层次）：`dark moody background, misty smoke, magical atmosphere`
5. **⑤ 色调**（冷暖分离、饱和倾向）：`cool blue and purple tones with warm pink skin undertones`
6. **⑥ 风格**（媒介 + 笔触 + 质感，LoRA 在这一段发力最猛）：`anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed`

风格段落点：
- **动漫向**：`anime illustration, cel shading, flat colors, clean lineart, soft bloom, film grain`
- **写实向**：`photograph, realistic skin texture, 85mm lens, natural window light, film grain, kodak portra`
- **复古胶片向**：`analog photograph, vintage film grade, kodak gold, warm highlights, slight halation, soft grain`

官方固定面部光保护尾缀（注：本仓库使用 `Krea 2 Turbo CFG 1.0`，正向禁写 `no xxx`，按需仅取正向部分）：
- 短版（`README.md`）：`soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face`
- 完整版（`docs/prompt-guide.md`）：`soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow`

官方可复制示例（半写实，`krea2_turbo_nvfp4`，LoRA `1.5`，`1824×1024`，seed `20261025`，`10 steps / CFG 1.0`，`euler + simple`）：
```text
1 girl, long messy white hair with dark blue inner streaks, wide-brimmed dark hat with red ribbon, round monocle and tinted glasses, white collared shirt with red bowtie, holding a long smoking pipe, serene expression, soft blue eyes, close-up portrait, slight low angle, shallow depth of field, soft even frontal face lighting, rim lighting on hair, dark moody background, misty smoke, magical atmosphere, cool blue and purple tones with warm pink skin undertones, anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed, soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow
```

---

## 四、条件式负向词与堆叠说明（`docs/prompt-guide.md` / `install.md` / `faq.md`）

按需负向词（默认留空）：
- 出现字母 / 水印：`text, watermark, signature, letters, logo`
- 人脸吃阴影、半边黑：`harsh shadow, chiaroscuro, dramatic side lighting, dark face`
- 压掉日式校服元素：`sailor collar, pleated skirt, thigh-high socks, school uniform`
- 画面过曝 / 碎光：`overexposed, blown highlights, bloom explosion`

加载与堆叠要点：
- 仅 DiT 权重，使用 `LoraLoaderModelOnly`（`clip = 0`）；绝不叠加同系列不同 rank 档位（如 `r128 + r64`）。
- Turbo 底模 `CFG` 保持 `1.0`（拉高易炸高光）；量化 / Turbo 底模上效果略弱于全精度 `raw bf16`，可上调 `0.1–0.2`。
- 权重 `1.0` 为设计强度，`1.3–1.5` 氛围/胶片感更重（官方样张用 `1.5`；`>1.5` 会以微细节换氛围）。
- 混叠顺序与起点：`先画风 / 人物，再上光影`，将 `极光旧梦` 放 LoRA 链**最后**；常见起点为 `极光旧梦权重 1.0 + 另一个 0.6 左右`；多个画风 LoRA 会互相稀释。
