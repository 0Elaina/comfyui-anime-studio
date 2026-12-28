# 角色专属档案 · Purple Sister

> 本文件仅记录 **Purple Sister** 的专属视觉事实、LoRA 实测参数与避坑经验，作为跨会话唯一真相。通用创作原则见 [PROMPTS.md](../PROMPTS.md)，训练流程见 [LORA_TRAINING.md](../LORA_TRAINING.md)。

---

## 一、身份边界与核心锚点（仅依据官方原图）

- **正式触发词**：`purple sister`（与变身前 `nepgear` 为两个明确区分的状态，严禁混称）。
- **头发**：超长分层淡粉色长发（冷光下偏粉紫/丁香紫，下摆发梢微透淡黄白/淡紫）；贴脸长鬓发 + 画面左侧太阳穴处外翘一簇发尾。
- **眼睛**：大而圆润的**上深蓝紫 → 下冰蓝发光渐变虹膜**，内部带 **`⏻` 电源键发光瞳纹**（开顶圆环 + 竖线）。
- **身材与年龄感（高频踩坑项！）**：
  - 官方 HDD 形态为**少女向轻成熟过渡、匀称修长且线条柔美的身材**——**绝非幼瘦平胸，也绝非夸张巨乳**，而是**中等偏饱满的自然胸型 + 纤细腰身 + 修长匀称双腿**。
  - **写词分寸**：用克制精准词（如 `well-proportioned feminine figure, medium-full bust, slender waist`）稳住官方曲线；**避免**写 `petite / flat / narrow flat torso` 或只写宽大松垮棉裙把曲线吞平，也**禁用** `huge / massive` 走向夸张另一极端。
- **可变造型**：发饰、头饰、配饰、服装、发型全部按当次场景自由适配——可戴原版、可完全不戴、可换别的位置或重设整体发型，**不默认左侧太阳穴位置必须挂一枚发饰/发夹**；只要保住发色/瞳色/神态/匀称身材即可。

---

## 二、现役自训 LoRA 与实测坐标

- **定版权重**：`purple_sister_krea2_v2.safetensors`（`447.6 MB`，`v1` 1020 步 + 6 张 `768` 桶眼部特写精修 368 步，`dim=32 / alpha=16`，仅训 DiT 无 TE 权重）。
- **加载节点**：新版前端 `Power Lora Loader` 截断第 14 项后文件，选本模型统一用 **`ComfyUI-lyw-MA-Loader`**（`设置 → 布局设置` 可开启独立 `CLIP` 列；本角色核无 TE 权重，`CLIP` 滑条不影响它）。
- **推荐组合（叠加画风核一律 `CLIP = 0.00`，`euler/simple`）**：
  - **克制五核（综合最佳）**：`v2 1.00` + `Lumen 0.55` + `AURORAL 0.45` + `z3zz4 0.30` + `Rella 0.25` + `NeonCrystalArt 0.25`
  - **暖金通透双核（晴空/海风）**：`v2 1.00` + `AURORAL 0.85` + `Rella 0.45`
  - **单核光影**：`v2 1.00` + `Lumen 0.65～0.75`
- **默认通道**：优先纯 **`Krea 2` 二采直出**（脸最像、速度最快）；超复杂分区构图或文字排版才切 `MOSS → Krea 2`。

---

## 三、常用核心词块（按需拼装）

- **外貌与身材基础块（每次必带）**：
  ```text
  purple sister, long pale pastel pink hair fading to soft lavender at the tips, large luminous eyes with deep dark blue-violet upper irises fading to bright ice cyan lower irises, well-proportioned feminine figure, medium-full bust, slender waist
  ```
- **需要经典白紫装甲 / 原版发饰时按需补**：
  ```text
  circular white-lavender-and-black mechanical hair ornament with a glowing cyan core on the left side of her head, high-collar sleeveless white-and-lavender mini-dress processor unit with chest keyhole cutout, detached white sleeves and white gloves, floating angular hip thruster pods, white thigh-high stockings with grey garter straps, pointed lavender-tipped high-heel boots
  ```

---

## 四、本角色专属避坑清单

1. **字面色词染紫**：未训 TE 下裸写 `purple sister` 会被 `Qwen3-VL-4B` 把 `purple` 当颜色指令染成深紫毛紫瞳——**必须显式写回淡粉发 + 深蓝紫→冰蓝瞳**。
2. **身材被画瘦平 / 大头**：宽大衣服（如棉裙/松垮开衫）叠加 `petite` 词极易把胸线与腰身吞平或拉成 4.5～5 头身大头；**务必带匀称中丰曲线描述 + 明确景别**，同时克制不过度。
3. **强柔光吞瞳纹（取舍与实测补救）**：8 步 Turbo + 强逆光柔光下，`⏻` 顶部 1px 白竖杠易融进高光圆环。**日常出图直接用 `Krea 2` 直出省心**；仅在极少数主打神图确实想补清晰 `⏻` 时，单独走一次 `Qwen 2.1 Edit`（`<image1>` 成品、`<image2>` `real_02_closeup_cg_official.png`，**必开 `resolution=2048` 防总像素预算压缩**，`switch_1=False`，极简短词只改眼珠——实测自然不诡异，但整图会轻微变味，按需使用即可，不必做繁琐手工合成）。
4. **`AURORAL` 权重过高**：单开/叠到 `1.0+` 且配 `MOSS` 低 `denoise` 时容易洗淡瞳色、削弱原脸辨识度；日常配 `v2` 时建议压在 `0.45～0.85`。
5. **忌惯性在原位补发饰**：别每次一写日常造型就条件反射在左侧原位塞个替代发夹；要么真戴原版、要么干脆光头不戴、要么换到别处或换整体发型。
