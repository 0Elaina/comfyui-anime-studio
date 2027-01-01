# 角色专属档案 · 原创天蓝发少女（暂未定名）

> 仅固定人物外貌锚点，不带入原参考图服饰、道具与场景。通用原则见 [PROMPTS.md](../PROMPTS.md)。

---

## 一、核心身份锚点

- **气质与身材**：`a pretty young anime heroine with graceful well-proportioned height, a curvy figure, a generous full bust, and a slender narrow waist`
- **发色**：`clear sky-blue hair with bright cyan highlights`
- **眼睛与肤色**：`large clear deep sapphire-blue to bright aqua gradient anime eyes with dark navy upper irises, distinct dark pupils, crisp dark upper eyelashes, and bright white catchlights, fair bright skin with a soft pink blush`

---

## 二、造型与推理配置

- **原设发型（默认基线，可随造型更换）**：`very long straight silky hair flowing past her waist, neat feathered bangs, a thin curved ahoge loop at the crown, and a small side braid tucked into a neat low bun behind her ear`
- **质感与画风**：遵循 `Lumen v1.1` 逆光高饱和二次元人像定位，交代光源方向与明暗轮廓光；以简洁统一的单品轮廓呈现身材曲线，线条纤细、衣物过渡流畅。
- **现役配置**：无角色 LoRA；默认 `Krea 2 Turbo Int8`（`16:9 / 2616×1472`，`10 步 euler/simple → bicubic 1.75× → 二采 start_at_step=8/12 · CFG 1.0`，负向留空），已实测 **`Krea2Rella_c1-st8000` `0.70` + `Lumen_Krea2_v1.1` `0.50`**（`lyw-MA-Loader`），遵循 [Krea 2 官方自然语言写法](../references/krea2_official_prompting.md)。
