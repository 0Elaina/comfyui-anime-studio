# Krea 2 官方提示词规范摘录（`krea-ai/krea-2`）

> 抓取日期：`2026-12-31`（由浏览器直接读取 [docs/prompting.md](https://github.com/krea-ai/krea-2/blob/main/docs/prompting.md) 与 [docs/expansion.txt](https://github.com/krea-ai/krea-2/blob/main/docs/expansion.txt)）。

---

## 一、`docs/prompting.md` 核心规则

- **自然语言优先**：推荐自然语言长句或紧凑短语；Turbo 模型最高支持直出 `2K` 分辨率。
- **可详可简**：详尽长提示词效果最佳，但极简提示词也能出高质量图。
- **文字渲染**：需要画面出现的字用英文双引号括起。
- **扩写系统提示词**：仓库提供 `docs/expansion.txt` 作为 LLM 扩写提示词的系统指令。

### 官方二次元示例原文（均由 Turbo 2K 直出）

1. **`anime.png`（近景肖像）**
```text
close-up anime portrait of a young woman, large amber-brown eyes with intricate sparkling reflections, index finger delicately touching a subtle smile, messy dark blue hair with loose strands crossing her face, white and navy school uniform, bright high-key lighting, luminous shadows with cool blue undertones, detailed digital painting, dynamic tilted framing, shallow depth of field on hand
```

2. **`sailor.png`（动态水手服）**
```text
A dynamic digital painting of a joyful girl in a sailor uniform stretching her arms high against a solid vibrant blue background. She has short dark windblown hair, amber eyes, and a bright smile. She wears a white shirt, striped blue collar, flowing red neckerchief, and a billowing blue pleated skirt. Expressive thick brushstrokes and bold shading emphasize energetic motion.
```

3. **`wind.png`（蓝天回眸）**
```text
young woman looking over her right shoulder, anime-style illustration, messy black hair blowing dynamically in the wind, striking green eyes, subtle neutral expression, oversized white button-down collared shirt with soft blue shadows, vibrant deep blue sky background, bright fluffy white cumulus clouds, silhouetted utility poles with power lines, low angle portrait, cinematic sunlight, crisp cel-shaded aesthetic
```

---

## 二、`docs/expansion.txt` 关键约束

- **忠实原意**：保留原始主体、动作、颜色与空间关系，不凭空新增未暗示的道具/角色/元素。
- **可解析结构**：把主体与其自身属性、动作归组在一起；姿态、互动与空间关系用落地具体的说法。
- **避免过度微操（Avoid Over-Specification）**：输入未要求时，不要硬编过度细致的服装、材质、配色或场景细节。
- **单段连贯文本**：输出单段文字，不用列表、JSON 或 Markdown。
- **保留用户指定媒介**：用户写了插画/照片/手绘/3D 就保持对应媒介，不擅自切换。
