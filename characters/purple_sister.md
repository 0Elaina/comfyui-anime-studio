# 角色专属档案 · Purple Sister

> 仅记录 **Purple Sister** 的专属设定与实测结论。通用原则见 [PROMPTS.md](../PROMPTS.md)，训练流程见 [LORA_TRAINING.md](../LORA_TRAINING.md)。

---

## 一、角色设定

- **触发词**：`purple sister`（与变身前 `nepgear` 严格区分）。
- **头发**：超长分层淡粉色长发（冷光下偏粉紫，发梢微透淡黄白/淡紫），贴脸长鬓发，左侧太阳穴处外翘一簇发尾。
- **眼睛**：上深蓝紫 → 下冰蓝渐变虹膜，带 **`⏻`** 瞳纹。
- **身材**：匀称修长、中等偏饱满的自然曲线与纤细腰身。
- **造型**：服装、发型、发饰均随画面自由搭配；纯文字直出易把原版发饰画崩（勿写 `mechanical` 词），日常直接省去或换成简单小配件。

---

## 二、现役 LoRA 与推荐组合

- **权重**：`purple_sister_krea2_v2.safetensors`（`447.6 MB`，无 TE 权重；优先纯 **`Krea 2` 二采直出**）。
- **加载器**：使用 **`ComfyUI-lyw-MA-Loader`**（避开 `Power Lora Loader` 截断 bug；叠加画风核一律 `CLIP = 0.00`，`euler/simple`）。
- **推荐组合**：
  - **克制五核**：`v2 1.00` + `Lumen 0.55` + `AURORAL 0.45` + `z3zz4 0.30` + `Rella 0.25` + `NeonCrystalArt 0.25`
  - **晴空通透双核**：`v2 1.00` + `AURORAL-1.3 1.00` + `tekito_midori 0.30`（高明度清透色盘表现稳定；深暗暖褐强逆光易出噪点与发脏）
  - **暖金通透双核**：`v2 1.00` + `AURORAL 0.85` + `Rella 0.45`
  - **单核光影**：`v2 1.00` + `Lumen 0.65～0.75`

---

## 三、基础词块

- **基础外貌（必带）**：
  ```text
  purple sister, long pale pastel pink hair fading to soft lavender at the tips, warm healthy peach skin with a soft blush, expressive eyes with deep dark blue-violet upper irises, bright ice cyan lower irises, distinct dark pupils, and crisp catchlights, natural well-proportioned feminine figure, medium-full bust, slender waist
  ```
- **纯裸发锚点（不戴发饰时使用，同时省去全部发饰词）**：
  ```text
  clean plain bangs and smooth bare hair on both sides, open bare temples
  ```
- **经典白紫装甲（按需拼装）**：
  ```text
  high-collar sleeveless white-and-lavender mini-dress processor unit with chest keyhole cutout, detached white sleeves and white gloves, floating angular hip thruster pods, white thigh-high stockings with grey garter straps, pointed lavender-tipped high-heel boots
  ```

---

## 四、关键提示

1. **防字面染紫**：未训 TE 下触发词 `purple` 会被当成颜色指令，必须显式写回淡粉发与蓝紫→冰蓝瞳。
2. **稳住比例与神态**：写清景别与自然头身比，交代健康肤色与清晰瞳仁高光（防强光洗白眼睛或过度纤细）。
3. **角色 LoRA 装甲先验边界**：受原版装甲训练集（胸口镂空、实心过膝袜）影响，三角领口易残留符号（可用开放 V 领或领结填满避开）；过膝袜易偏实心不透明，纯文字难以彻底压透，确需强透肉质感时走 `Qwen 2.1 Edit` 局部精修。无发饰造型时省去全部发饰词并带正向裸发锚点。
4. **精修入口**：仅在单图已满意且确需补清晰 `⏻` 瞳纹或精确原版发饰时，走 `Qwen 2.1 Edit`（`resolution=2048`、`switch_1=False`）局部替换。
