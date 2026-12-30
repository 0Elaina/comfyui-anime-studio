# Krea 2 现役画风 LoRA 官方一手资料摘录

> 抓取日期：`2026-12-30`（由浏览器直接访问 Hugging Face / ModelScope 官方模型原页整理，未出现字段明确标「原页未写明」）。

---

## 1. `Krea2Void_c1-st8000.safetensors`

- **来源**：[RunningHubAI/rh-krea2-void-style-lora](https://huggingface.co/RunningHubAI/rh-krea2-void-style-lora)（原作者：`RunningHub-@十二雪`，原页指向 `https://www.runninghub.cn/model/public/2073666467010277378`）
- **原页说明**：`Krea2-Void Style`；微调自 `krea2`；文件大小 `224 MiB`。
- **触发词 / 推荐权重 / 采样参数 / 示例提示词**：原页未写明。
- **社区用法参考**：见 [bilibili_prompts.md](bilibili_prompts.md) `BV1ByUYzwEK9` 片内卡片（`Krea2Void_c1-st8000 0.60`）。

## 2. `krea2_wlop_v1_000006000.safetensors`

- **来源**：[RunningHubAI/rh-krea2-wlop-lora](https://huggingface.co/RunningHubAI/rh-krea2-wlop-lora)（原作者：`RunningHub-@V_ZION`，原页指向 `https://www.runninghub.cn/model/public/2070664366835453954`）
- **原页说明**：`水彩幻想油画风格`；微调自 `krea2`；文件大小 `218 MiB`。
- **触发词 / 推荐权重 / 采样参数 / 示例提示词**：原页未写明。

## 3. `Krea2_AnimeColor_NeonCrystalArt.safetensors`

- **来源**：[zhouwenbin1994/Krea2_AnimeColor_NeonCrystalArt](https://www.modelscope.cn/models/zhouwenbin1994/Krea2_AnimeColor_NeonCrystalArt)（`Krea2_漫彩_晶体霓虹绘`，`@AIGC特异点提供`，`Apache-2.0`）
- **训练信息**：基础模型 `krea/Krea-2-Turbo`，`DiffSynth-Studio`，训练数据量 `52`，总训练步数 `10000`（`2026-08-04` 更新）。
- **触发词**：**`jingti`**（原页明确标注 `触发词： jingti`）。
- **推理代码参数**：`num_inference_steps=8, cfg_scale=1, mu=1.15`（原页未指定 LoRA 权重）。
- **作品区可见标题**（提示词需登录查看）：`夜色中的酒杯与蓝发男子`、`圣光王座的光辉女性`、`银发琥珀眼的优雅女子`、`银发舞者星夜之跃`、`紫发猫耳少女的优雅姿态`、`暗夜绅士风范`。

## 4. `Krea2Rella_c1-st8000.safetensors`

- **来源**：[shijingyuan0186/Krea2Rella](https://www.modelscope.cn/models/shijingyuan0186/Krea2Rella)（`@十二雪提供`，`Apache-2.0`）
- **训练信息**：基础模型 `krea/Krea-2-Turbo`，`DiffSynth-Studio`，训练数据量 `69`，总训练步数 `8000`（`2026-07-04` 更新；含 `c1-st1000`～`c1-st8000` 档位）。
- **触发词**：原页字段为空。
- **推理代码参数**：`num_inference_steps=8, cfg_scale=1, mu=1.15`（原页未指定 LoRA 权重）。

## 5. `tekito_midori_k2_c1-st6000.safetensors`

- **来源**：[storyaura/tekito_midori_k2](https://www.modelscope.cn/models/storyaura/tekito_midori_k2)（`@故事提供`，`Apache-2.0`）
- **训练信息**：基础模型 `krea/Krea-2-Turbo`，`DiffSynth-Studio`，训练数据量 `60`，总训练步数 `6000`（`2026-08-03` 更新；`F16`，含 `c1-st1000`～`c1-st6000` 档位）。
- **触发词**：原页字段为空。
- **推理代码参数**：`num_inference_steps=8, cfg_scale=1, mu=1.15`（原页未指定 LoRA 权重）。
