# Krea 2 角色 LoRA 自训复用手册（L4 24GB 实测沉淀）

> 源自 `purple_sister_krea2_v2` 全流程实战，供后续新角色直接照抄复用。**零 HF Token**，配套笔记本：[Train_Krea2_PurpleSister_LoRA.ipynb](Train_Krea2_PurpleSister_LoRA.ipynb)（换角色时改 `OUTPUT_NAME`、Drive 数据目录与 `.txt` 触发词即可）。

---

## 一、开练前 3 条设计铁律

1. **练 `Raw`、用 `Turbo`**：始终在未蒸馏 `krea2_raw_int8_convrot.safetensors` 上训，成品直接挂日常 `krea2_turbo_int8_convrot`。
2. **先划清触发词与锚点**：
   - 使用**正式英文名**，不同形态/状态明确分开（例：`purple sister` 与 `nepgear` 严禁混标）。
   - **角色锚点只以真实参考图像素为准，严禁盲猜**；可拆卸配件（发卡/装甲/光翼/武器）不当锚点，全部写进英文标注解耦，确保后续能**自由换装 + 让位于主力画风 LoRA**。
3. **本机洁净**：临时脚本放 `tmp/`，素材与压缩包放 `datasets/`（均已 `.gitignore`），**不污染系统盘**；本机脚本统一 `uv run --with ...`，禁全局 `pip install`。

---

## 二、数据集黄金配比（小众 IP 推荐 `18～25` 张）

- **真实锚点（6～10 张）**：优先从 Danbooru（匿名搜索限制最多 **2 个 tag**）筛选高分 SFW 单人高清图，剔除异形态/AI 图/Q 版/3D/黑白/漫画/水印；裁掉角落版权字，透明底 PNG 垫浅灰底，超大图缩至长边 `2048px`。
- **`Qwen 2.1 Turbo Edit` 合成扩图（7～10 张）**：
  - 槽位固定 3 张画风一致的官方参考图（`images.image_1/2/3`），`resolution=1280`、`custom_size=True`、`switch_1=False`（关 PE）。
  - **关键避坑**：**严禁硬描述瞳纹细节或写实光影词**（会把眼珠画成诡异发光 UI 贴纸，掉恐怖谷）！
  - **已验证短指令骨架**（让参考图自己带眼睛与 2D 画风，若显成熟加 `slightly rounder face and shorter chin`）：
    ```text
    Draw the exact same girl from <image1>, <image2>, and <image3> in the exact same clean 2D Japanese anime art style, eyes, hair color, and hairstyle, with a slightly rounder face and shorter chin matching her youthful proportions in <image1> and <image3>. Remove the hair ornament on the left side of her head so her hair is bare. Change her outfit to <新服装>. Frame her <景别/角度> in <新场景与光影>, <自然神态>. Keep her exact eye design from <image1>, <image2>, and <image3>.
    ```
  - **必补结构**：约 **40%+ 无发饰日常换装** + **多种光影**（暖窗/雨夜霓虹/晴空海边/暗夜逆光/夕阳）+ **1 张三视图裁出纯侧面与纯背影**（删掉与原图重复的正面）。
- **首轮就塞眼部特写（省掉返工 v2！）**：若角色带精细瞳纹/特殊瞳孔（如 `⏻`），**第一轮就从高清原图与优质无发饰扩图中裁 4～6 张大头眼部特写**（放大到长边 ~`768px` 吃满训练桶，且保留约 1/3 无发饰特写防发卡回粘）。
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

1. **【头号大坑】触发词含颜色词会被字面染色！**
   - 因未训练 Text Encoder（`Qwen3-VL-4B`），触发词里若含 `purple / black / white / red / blue` 等色词，裸写触发词会被直接当字面色词染改发色/瞳色（例：`purple sister` → 深紫毛紫瞳）。
   - **铁律**：正向提示词**必须显式写回真实发色与瞳色**（官方角色名仅作增强项）。
2. **权重怎么挂**：`dim=32 / alpha=16` 的等效缩放为 `0.5×`。确认无过拟合后，**单跑 `0.85～1.0`，叠强画风（如 `Lumen`）推荐角色挂 `1.0` + `Lumen 0.65～0.75`**，并把上虹膜暗部写实以防柔光洗白。
3. **极细瞳纹物理边界**：8 步 Turbo 蒸馏 + 强柔光逆光下，1px 级白色细节（如 `⏻` 顶部竖杠）先天容易融于高光圆环——不要无止境烧 CU 重训；极少数超近景特写直接拿成品走 `Qwen 2.1 Edit` 10 秒补眼珠最划算。
4. **验收顺序（固定 `Seed` 横向对比）**：① 未见场景无发饰换装（验解耦与身份）→ ② 经典全套服装（验配件召回）→ ③ 叠主力画风逆光（验抗洗白与光影融合）。
5. **ComfyUI 前端截断 Bug**：新版前端下 `rgthree` `Power Lora Loader` 弹窗（`LiteGraph.ContextMenu`）会**固定截断在第 14 项**（后端 API 正常全有）。选后排/角色 LoRA 一律用 **`ComfyUI-lyw-MA-Loader`**（`设置 → 布局设置` 可打开独立 CLIP 列；列表多时用搜索框或 `↓倒序`；仅 DiT 角色 LoRA 无 TE 权重，CLIP 滑条对其无影响）。
6. **收尾清理**：只留冠军 `.safetensors` 放进 `MyDrive/ComfyUI_Data/models/loras/`，删掉多余中间档（省 ~2～3 GB），Colab 结束点「断开连接并删除运行时」。
