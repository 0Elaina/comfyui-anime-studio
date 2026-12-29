# Krea 2 角色 LoRA 自训复用手册（L4 24GB 实测沉淀）

> 供后续新角色直接复用，**零 HF Token**。配套笔记本：[Train_Krea2_Nepgear_LoRA.ipynb](Train_Krea2_Nepgear_LoRA.ipynb)（归档样本：[Train_Krea2_PurpleSister_LoRA.ipynb](Train_Krea2_PurpleSister_LoRA.ipynb)）。换角色时改 `OUTPUT_NAME`、Drive 数据目录与 `.txt` 触发词即可。

---

## 一、开练前 3 条设计铁律

1. **练 `Raw`、用 `Turbo`**：始终在未蒸馏 `krea2_raw_int8_convrot.safetensors` 上训，成品直接挂日常 `krea2_turbo_int8_convrot`。
2. **先划清触发词与锚点**：
   - 使用**正式英文名**，不同形态/状态明确分开。
   - **角色锚点只以真实参考图像素为准，严禁盲猜**；可拆卸配件（发卡/装甲/光翼/武器）不当锚点，全部写进英文标注解耦，确保后续能**自由换装 + 让位于主力画风 LoRA**。
3. **本机洁净**：临时脚本放 `tmp/`，素材与压缩包放 `datasets/`（均已 `.gitignore`），**不污染系统盘**；本机脚本统一 `uv run --with ...`，禁全局 `pip install`。

---

## 二、数据集黄金配比（小众 IP 推荐 `18～25` 张）

- **真实锚点（6～10 张）**：优先从 Danbooru（匿名搜索限制最多 **2 个 tag**）筛选高分 SFW 单人高清图，剔除异形态/AI 图/Q 版/3D/黑白/漫画/水印；**严控头身比一致性（淘汰萌系大头窄肩/极端俯拍大头/同构图多裁切重复图）**；裁掉角落版权字，透明底 PNG 垫浅灰底，超大图缩至长边 `2048px`。
- **`Qwen 2.1 Turbo Edit` 合成扩图（7～10 张）**：
  - 槽位固定 2～3 张**头身比修长均衡**的官方参考图（`images.image_1/2/3`，**严禁混入大头特写 CG 当参考**），`resolution=1280`、`custom_size=True`、`switch_1=False`（关 PE）。
  - **关键避坑**：**严禁硬描述瞳纹细节或写实光影词**（会把眼珠画成诡异发光 UI 贴纸，掉恐怖谷）！**慎写 `slightly rounder face and shorter chin`**（会连带把扩图整体压成大头短身娃娃），改为显式锚定目标头身比（如 `slender 6.5-to-7-head-tall teenage girl proportions, smaller refined head, balanced shoulder width, long graceful legs`）。
  - **已验证短指令骨架**（让参考图自己带眼睛与 2D 画风）：
    ```text
    Draw the exact same girl from <image1> and <image2> in the exact same clean 2D Japanese anime art style, hair color, and eyes, preserving her exact slender 6.5-to-7-head-tall teenage girl proportions, smaller refined head, balanced shoulder width, and long graceful legs from <image1> and <image2>. Remove the hair ornament on the left side of her head so her hair is bare. Change her outfit to <新服装>. Frame her <全身/膝上/中远景角度> in <新场景与光影>, <自然神态>. Keep her exact eye design from <image1> and <image2>.
    ```
  - **必补结构**：约 **40%+ 无发饰日常换装** + **多种光影**（暖窗/雨夜霓虹/晴空海边/暗夜逆光/夕阳）+ **1 张三视图裁出纯侧面与纯背影**（删掉与原图重复的正面）。
- **比例优先于瞳纹特写**：避免大量塞入 `eye_*` 大头眼部裁切（会拉偏全身/半身头身比），默认**零大头裁切**；极少数超近景确需清晰特殊瞳纹时，用 `Qwen 2.1 Edit` 单独补眼最稳。
- **英文 `.txt` 打标规范**：
  - 每张严格以**触发词开头**，自然语言描述，**零否定词（禁 `no / without / not`）**。
  - 显式写全：景别/姿势、表情、**可解耦配件（发饰/服装/翅膀/武器）**、背景、光影方向、画风质感。

---

## 三、工具链与 L4 24GB 实测参数（零试错）

- **选 `musubi-tuner` 而非 `ai-toolkit`**：直吃无门禁 `Comfy-Org/Krea-2` 单文件、原生 `--timestep_sampling krea2_shift`，避开 `ai-toolkit` 的 `qfloat8 + layer_offloading` 反向崩溃与 PyTorch 24GB 显存暴涨回归。
- **依赖锁版**：按官方 `pyproject.toml` 锁死 `transformers==5.17.0`、`huggingface-hub[hf_xet]==1.32.0`、`diffusers==0.40.0`、`safetensors==0.8.0`，并用 `--no-deps` 安装不覆盖 Colab 原生 `torch/triton`（忽略无害的 `opencv-python` resolver 提示）。

| 配置项 | 实测值 / 推荐 | 踩坑依据 |
| :--- | :--- | :--- |
| 底模 / 量化 | `krea2_raw_int8_convrot.safetensors` + `--convrot_int8` | 12.57 GB 省一半下载，走融合 Triton INT8 GEMM（不混用 `--fp8_base`） |
| 分辨率桶 | **`768`** + `enable_bucket=true` | `1024` 桶 L4 跑 `12.4 s/it`（6h+ 太贵）；`768` 桶稳快得多 |
| 显存与速度 | **`--gradient_checkpointing`** + `batch_size=1` | 关 checkpointing + `int8_bwd` 在 L4 24GB **差 80 MB OOM**；`batch_size>=2` 会触发 step-0 假死 |
| 实测速度 | **`6.85 s/it`**（`1020` 步 ≈ `1h57m` ≈ 4～5 CU） | 预缓存后释放 8.3 GB TE 权重；改分辨率只需重缓存 `*_kr2.safetensors` 潜空间（保留 `*_te.safetensors`） |
| 核心超参 | `dim=32 / alpha=16`、`adamw8bit`、`lr=1e-4`、`cosine`、`warmup=40` | `krea2_shift` 无需手填 `discrete_flow_shift`；关掉训练中采样预览 |
| 备份与续训 | 每 `200` 步实时回传 Drive；续训用 `--network_weights`（`lr=5e-5`） | **目标路径必为 `MyDrive/ComfyUI_Data/models/loras/`**（少一层 `ComfyUI/`！） |

---

## 四、推理验收、前端避坑与高频陷阱

1. **未训 TE 时触发词含颜色词会被字面染色**：触发词若含 `purple / black / white / red / blue` 等色词，裸写触发词会被 `Qwen3-VL-4B` 当成字面色词染改发色/瞳色，正向词必须显式写回真实发色与瞳色。
2. **权重怎么挂**：`dim=32 / alpha=16` 的等效缩放为 `0.5×`。确认无过拟合后一般从 **`0.85～1.0`** 起测，叠强画风 LoRA 时再按盲测结果微调两者主次。
3. **极细瞳纹物理边界**：8 步 Turbo 蒸馏 + 强柔光逆光下，像素级白色瞳纹细节易融于高光圆环；超近景确需时直接拿成品走 `Qwen 2.1 Edit` 局部补眼。
4. **验收顺序（固定 `Seed` 横向对比）**：① 未见场景无发饰换装（验解耦与身份）→ ② 经典全套服装（验配件召回）→ ③ 叠主力画风逆光（验抗洗白与光影融合）。
5. **ComfyUI 前端截断 Bug**：新版前端下 `rgthree` `Power Lora Loader` 弹窗（`LiteGraph.ContextMenu`）会**固定截断在第 14 项**（后端 API 正常全有）。选后排/角色 LoRA 一律用 **`ComfyUI-lyw-MA-Loader`**（`设置 → 布局设置` 可打开独立 CLIP 列；列表多时用搜索框或 `↓倒序`；仅 DiT 角色 LoRA 无 TE 权重，CLIP 滑条对其无影响）。
6. **收尾清理**：只留冠军 `.safetensors` 放进 `MyDrive/ComfyUI_Data/models/loras/`，删掉多余中间档（省 ~2～3 GB），Colab 结束点「断开连接并删除运行时」。
