# B 站核心参考库一手提示词与参数摘录

> 抓取日期：`2026-12-30`（经浏览器实际访问页面提取简介、置顶/高赞评论与采样关键帧原文）。未捕获的中间页不作补写。
>
> **状态**：已抓取 `BV1unC1zBEtd`、`BV1ByUYzwEK9`、`BV15FSGzvEth`；已部分抓取（未登录受限于 `360P` 与登录弹窗，仅含简介/前 2 条评论/可读前段帧）`BV1ujUkzGEaG`、`BV1FLmZzNEhg`；**待抓取**：`BV1mMxY6TEnH`、`BV1YXs26SEVd`。

---

## 一、`BV1unC1zBEtd` — 辞雪沐春

- **标题**：`【Krea 2】原来二次元还能这么画？这次把提示词都公开了！`（`2026-12-13`，`06:03`）
- **链接**：https://www.bilibili.com/video/BV1unC1zBEtd/
- **简介要点**：散图作品提示词长度不固定；有段落大意和中文翻译版；所有作品均为个人使用 `k2` 一次生成制作无后期处理。
- **高赞评论**：无置顶；热评 `旭多宝`：「模型认识一些热门角色，冷门角色得自己炼了」。

### 已采样帧原文与参数
1. **Slide 01 `星轨流形 / PULSE ATTRACTOR`**（`1920×1080` 原生单阶直出，`Krea 2 Turbo FP8`，`er_sde / simple · 12步 · CFG 1.0 · ZeroOut`，`wlop`，`Seed 834391140638803`，`437 Words`）
   - LoRA：`si_(wooupp) 0.60`、`z3zz4-k2-4 5000 0.55`、`KREA_MIDJ_1 0.50`、`wlop 4000 0.40`、`light 2000 0.40`、`Krea2Rella 8000 0.40`
   - 英文原文（`1/3`）：
     ```text
     01 • SUBJECT & POSE
     Create a wide 16:9 cinematic data-art poster featuring Hatsune Miku as the only humanoid character. Position her slightly right of center in a waist-up three-quarter pose, occupying roughly one third of the image. Keep a broad area of quiet midnight-black negative space across the upper-left and far-left regions. Her face is fully visible inside a narrow clean halo, while her long twin tails curve outward and merge visually with the surrounding flow field.
     02 • SANKEY FLOW NETWORK
     Build the main composition as a radial energy network inspired by an artistic Sankey diagram, orbital mechanics, particle-flow visualization, and audiovisual motion graphics. Establish an invisible attractor near the character's upper torso. Let several broad translucent streams enter from the left and lower-left edges, curve around the head without touching the face, converge near the shoulders and hands, then divide into finer branches that expand toward the right edge.
     ```
2. **Slide 02 `零点视界 / HORIZON: ZERO POINT`**（`1920×1080`，`Krea 2 Turbo FP8`，`er_sde / simple · 12步 · CFG 1.0 · ZeroOut`，`z3zz4, Kani2reR`，`Seed 991078508517341`，`254 Words`）
   - LoRA（前 6 可见）：`houtei9_style_8000 0.54`、`SushiSpin-Style 0.46`、`Krea_2_in_real_3320… 0.40`、`z3zz4_v1-000010_pu… 0.30`、`z3zz4-k2-5 6000 0.28`、`AddMicroDetails_Kre… 0.10`
   - 屏幕中文分段：`01 • 建筑艺术主视觉基调`、`02 • 悬殊尺度与辽阔留白`（人物 <8% 高、75% 留白）、`03 • 球形巨构与线框叠加`、`04 • 编辑级排版与天体字标`、`05 • 冷冽色域与静寂呼吸感`。
3. **Slide 05 `雨窗微醺 / RAINGLASS REVERIE`**（`3:2`，`1760×1176`，`Krea 2 RedMix 2.1 INT8`，`190 Words`；采样落在原图鉴赏阶段，提示词栏隐藏）
4. **Slide 06 `淹没温室的提灯 / FLOODED CONSERVATORY`**（`1920×1088 → ×1.2 Latent → 2304×1304`，`er_sde/simple 12步` + `euler 8步 denoise 0.4`，`CFG 1.0 · 显式反 3D 负向`，`wlop, Yoneyama Mai Style`，`Seed 1108753638055153`，`753 Words`）
   - LoRA（6 可见）：`z3zz4-k2-4 5000 0.45`、`si_(wooupp) 0.35`、`Krea2Rella 8000 0.30`、`KREA_MIDJ_1 0.30`、`wlop 4000 0.25`、`Yoneyama_Mai_Krea2 0.25`
5. **Slide 07 `晶羽解构舞台 / CRYSTALLINE UNFOLDING`**（`1920×1088 → 2304×1304`，`er_sde/simple 12步` + `euler 8步 denoise 0.4`，`Seed 979658581156559`，`592 Words`）
   - LoRA：`z3zz4-k2-4 5000 0.80`、`si_(wooupp) 0.60`、`KREA_MIDJ_1 0.50`、`wlop 4000 0.40`、`light 2000 0.40`、`Krea2Rella 8000 0.40`
   - 英文原文（`2/4`）：
     ```text
     03 • POISED WALKING PROFILE
     Position her slightly right of center in a full-body side-profile walking pose. Her body faces toward the right while her head turns subtly back toward the viewer, keeping one golden eye and the black double-bar hair clip clearly visible. Let one arm rest naturally near the waist and the other extend slightly behind her to reinforce the direction of movement. Her posture should be poised, weightless and fashion-editorial rather than combative.
     04 • DETACHED CRYSTAL PLUMES
     Keep the simple white dress visible as the central clothing layer. Around it, construct a separate system of translucent crystalline feather panels, sharp blue-black facets, narrow metallic fins and fragmented glass ribbons. These structures may radiate from behind the waist, shoulders and lower body, but they must remain detached accessories and environmental forms rather than literal biological wings.
     05 • DIAGONAL UNFOLDING FLOW
     Create the impression that the surrounding structure is unfolding as she walks. Large angular feather panels should fan diagonally from the lower center toward the right edge. Smaller fragments break into thin strips, transparent pixels and pointed glass slivers. Several long cobalt and black motion trails extend behind her toward the left, establishing a strong directional flow.
     ```
6. **Slide 08 `虚空信标与残翼 / SIGNAL APPARITION`**（`1920×1088 → 2304×1304`，`Seed 115587715864095`，`237 Words`）
   - LoRA：`si_(wooupp) 0.60`、`z3zz4-k2-4 5000 0.55`、`KREA_MIDJ_1 0.50`、`light 2000 0.45`、`wlop 4000 0.40`、`Krea2Rella 8000 0.40`
   - 英文原文（`2/2`）：
     ```text
     03 • MATTE-BLACK & OVEREXPOSURE
     Pure matte-black background with large areas of empty darkness, cold white overexposure around the character, deep indigo shadows, restrained electric-blue reflections and tiny crimson signal fragments. Add concentric celestial rings, faint orbital diagrams, suspended particles, broken interface frames, monochrome paper grain and subtle analog-screen noise. Her lower silhouette gradually dissolves into pixels without obscuring her face or hands.
     04 • SACRED DIGITAL APPARITION
     Sacred digital apparition, lonely futuristic atmosphere, dramatic monochrome contrast, refined anime anatomy, controlled glitch effects and cinematic depth. One character only, no twin tails, no curly hair, no black dress, no oversized chest, no horror anatomy, no readable text, no logo, no watermark.
     ```

---

## 二、`BV1ByUYzwEK9` — 辞雪沐春

- **标题**：`这哪是写词，分明是在写小说`（`00:40`）
- **链接**：https://www.bilibili.com/video/BV1ByUYzwEK9/
- **重要备注**：UP 主置顶/热评（`2026-12-18 21:55`）明说 **`这是moss跑的`**（虽然片内卡片标的是 `Krea 2` 参数与 LoRA）。
- **片内卡片参数（`B01 日常插画 — 雨天的草莓蛋糕`）**：`1920×1080 → 2208×1240 (nearest-exact ×1.15)`，`krea2_turbo_fp8`、`qwen3vl_4b_bf16`、`qwen_image_vae`，首轮 `12步 er_sde/simple · CFG 1.0 · ZeroOut`，放大重绘 `8步 euler/simple · denoise 0.4`。
  - 卡片列出 LoRA：`wlop_c1-st4000 0.60`、`si_(wooupp)_000001000 0.30`、`light_c1-st2000 0.59`、`Krea2Rella_c1-st8000 0.10`、`KREA_MIDJ_1 0.50`、`z3zz4-k2-4_c1-st5000 0.30`、`Aemeath_wuwa_krea2_aimisi 1.00`、`Krea2Void_c1-st8000 0.60`。

### 完整英文原文（`01/04`～`04/04`）
```text
Create a premium cozy anime editorial key visual in a wide 16:9 frame featuring one clearly recognizable casual-life version of Aemeath from Wuthering Waves.
Preserve her official facial features, vivid eyes, very long pink hair and signature star-shaped hair ornament, but replace her entire combat outfit with natural everyday clothing: a loose cream cable-knit cardigan worn open over a powder-blue cotton T-shirt, relaxed high-waisted navy wide-leg trousers, white ankle socks and simple soft-gray house slippers. Tie part of her long pink hair into a loose low ponytail while leaving several familiar face-framing strands and the remaining length flowing down her back. Add only a small gold star hair clip and a delicate blue pendant as subtle identity cues; use no armor, bodysuit, combat boots, weapon, glowing battle equipment or translucent combat panels.
First establish the complete scene without typography: set the image inside a warm lived-in apartment kitchen at four o'clock on a rainy Sunday afternoon. Design the room with honey-colored wooden cabinets, cream ceramic tiles, a broad central kitchen island, open shelves containing mismatched cups and bowls, a small dining nook, a hanging pendant lamp, cookbooks, a rain-covered sash window and a view of wet neighborhood trees and distant tiled rooftops.
Warm amber interior light contrasts with cool blue-gray rain light entering through the window. Keep the kitchen detailed and personal but tidy, with no commercial equipment or storefront appearance.

From this established domestic scene derive Aemeath's action: position her prominently on the center-right in a natural three-quarter standing pose beside the kitchen island, occupying approximately fifty-five percent of the frame height. She is actively decorating a small strawberry shortcake rather than posing for the viewer. Her left hand gently rotates a wooden cake stand while her right hand squeezes a cloth piping bag, creating the final curved line of cream around the cake.
Let her upper body lean slightly toward the cake, one foot move a relaxed half-step forward and her shoulders follow the circular decorating motion. She looks closely at the uneven cream line with a bright amused smile, as though trying not to laugh at her own mistake.
Keep both hands, the piping bag, cake and facial expression fully visible. Her cardigan sleeve has been casually pushed above one wrist, while her long ponytail and loose strands move slightly in the air from the open window.
Derive the dynamic middle ground directly from the kitchen activity: a thin cream ribbon curls from the piping bag onto the rotating cake, several tiny sugar particles remain suspended in warm light, steam rises from a nearby kettle, a lightweight recipe card lifts at one corner in the window breeze, the sheer curtain moves inward and rain droplets trace downward paths across the glass. Arrange these movements into one gentle circular flow around the cake and Aemeath's hands without crossing her face. Build the designed background with layered depth: the near kitchen island, a middle zone of shelves and preparation surfaces, then the dining nook and rain-covered window.

Place a small vase of fresh strawberries and leaves near the window, allow warm pendant-light reflections to appear on the ceramic tiles and use the counter edges, floorboards and window frame as converging perspective lines leading toward the cake.
Establish one natural defocused foreground source by positioning the camera immediately behind a large ceramic mixing bowl on the near side of the island; allow only its softly blurred cream-colored rim and a short section of one wooden spoon to enter from the lower-left edge as a single connected preparation object, occupying less than ten percent of the canvas and leaving all other borders open.
Only after the room, decorating action and character silhouette are fixed, determine the independent typography position: Aemeath, her hands and the cake occupy the center-right, while a calm region of softly lit cabinets and wall remains in the upper-left and middle-left. Place the exact title “SUNDAY RECIPE” there as an independent editorial artwork occupying approximately forty-three percent of the canvas width, ending before Aemeath's face and active hands. The title is not written, painted, projected, reflected or printed onto the cabinets, tiles, window, recipe card or any physical kitchen object.
Construct “SUNDAY” from monumental opaque warm-ivory high-contrast serif capitals with rounded cream-like terminals, strawberry-shaped internal cuts, restrained red color blocks, thin cocoa-brown shadows and crisp external contours. Construct “RECIPE” beneath it in lively hand-painted navy brush capitals with changing stroke pressure, dry-brush gaps, coral registration echoes and several small sugar-grain speckles contained inside the letter silhouettes. Keep every letter clearly recognizable and separate from the background.

Place the entire kitchen environment, moving curtain, steam, sugar particles and defocused bowl beneath the complete typography layer. Place Aemeath entirely above the complete typography layer.
Extend one lower brush terminal toward the center so the edge of her cardigan and the outer side of one trouser leg cover approximately six to eight percent of it, but keep all letters away from her head, chest, hands and cake. No title element may return in front of her.
Add a compact “AEMEATH” label, the handwritten phrase “the last strawberry was supposed to go on top,” the subtitle “雨の日のおやつ”, tiny recipe-style microtype, thin editorial rules and a small gold star seal, all remaining behind her on the same independent layer. The final compositing order is strict: complete kitchen scenery and natural foreground first, complete independent typography second, Aemeath entirely on top.
Finish with refined anime linework, expressive eyes, sophisticated cel shading, soft knitwear and cotton textures, warm skin rendering, realistic cream and strawberry detail, watercolor rain, subtle domestic reflections, restrained lithographic grain and cozy blue-and-amber cinematic lighting.
Keep exactly one Aemeath, preserve her recognizable face, pink hair and star accessory, maintain the casual everyday outfit and real cake-decorating interaction, and exclude her official combat costume, armor, weapons, transparent battle clothing, laundromats, washing machines, convenience stores, retail counters, title elements in front of the character, static mannequin posing, duplicate characters, malformed hands, extra limbs, signatures and watermarks.
```

---

## 三、`BV15FSGzvEth` — 辞雪沐春

- **标题**：`【提示词分享】相比于krea2遥遥领先的moss提示词！`（`10:30`，9 件作品 `C01`–`C09`）
- **链接**：https://www.bilibili.com/video/BV15FSGzvEth/
- **简介要点**：比较的是提示词顺从度与画面布局稳定性（`krea2` 有它的超模美学）；主流程为 `moss` 一采打布局、`krea2` 细化收尾。
- **两种接力参数**：
  - **Pattern A（`C01` `Krea 2 → MOSS`，`2688×1520`）**：`krea2_raw_fp8_scaled`（`er_sde/simple 8步 CFG 1`）→ `moss_image_base_bf16`（`euler/sgm_uniform 30步 CFG 3 denoise 0.50`）→ MOSS 精修（`er_sde/simple 15步 CFG 3 denoise 0.35`）。
  - **Pattern B（`C02`–`C09` `MOSS → Krea 2`，`2488×1392`）**：MOSS 起稿（`euler/sgm_uniform 16/30步 CFG 3`；`C04` 为 `moss_sft_8step_dmd_lora 1.00`，`5/8步 CFG 1`）→ Krea 收尾（`er_sde/simple 8步 CFG 1 denoise 0.50`）→ Krea 精修（`ddim/simple 10步 CFG 1 denoise 0.40`）。
- **负向提示词**：`Krea 负向置零`；MOSS 负向：
  ```text
  worst quality, bad anatomy, bad hands, extra fingers, extra limbs, extra toes, asymmetric eyes, text, watermark, signature, jpeg artifacts, oversaturated, flat lighting, extra people, duplicate character, blurry, lowres, daytime sky, clouds, bright sun, extra halos, multiple characters, cropped figure,Halo, nipples,
  ```

### 已采样英文原文
1. **`C01 抹茶甜品店`（分区坐标写法，`02/03`～`03/03`）**：
   - `场景 [-544, -960, 544, 960]`：`photo_background: full-bleed edge-to-edge warm milk-apricot cream vintage poster paper filling every pixel with zero outer frame, swept smoothly across the middle by a broad soft wavy Uji matcha-green graphic ribbon band and dotted with charming floating illustrated matcha leaves, glossy red strawberries, tiny cream stars, and subtle screenprint paper grain.`
   - `人物 [-496, -896, 544, 128]`：`Hatsune Miku positioned cheerfully on the left-center of the poster from the thighs up, her head a quarter of the frame height, leaning slightly forward with a radiant happy smile and sparkling aqua eyes looking straight at the viewer. In her right hand she holds up an ornate tall glass Uji matcha parfait layered with green tea jelly, red bean paste, white mochi pearls, whipped cream swirl, and a bright red strawberry; her left hand lifts playfully near her cheek in a welcoming gesture. Her voluminous turquoise twin tails are styled in bouncy soft curls tied with berry-red satin bows and white lace ribbons, sweeping gracefully across the center. She wears a charming Showa-retro kissaten cafe uniform: a crisp cream puffed-sleeve blouse, a tailored Uji matcha-green dress with a frilled white cotton apron, a berry-red collar ribbon, and retro cream-and-green headphones resting around her neck. Warm lively anime illustration shading, slender teenage build, matte skin.`
   - `文字 01 [-448, 128, -376, 704]`：`★ PURE CAFE // EST. 39`（奶油白复古无衬线，抹茶绿圆角胶囊条）
   - `文字 02 [-320, 80, 144, 912]`：`MATCHA` / `PARLOR`（复古圆润衬线主标题，抹茶绿/莓果红双色）
   - `文字 03 [192, 96, 320, 896]`：`UJI MATCHA PARFAIT • CREAM SODA • SHORTCAKE` / `HATSUNE MIKU RETRO KISSATEN COLLECTION`
   - `文字 04 [320, 768, 480, 896]`：`初音純喫茶`（右下角莓果红印章）
2. **`C06 星海夜曲 / STELLAR NOCTURNE`（`01/03`）**：
   ```text
   A luminous, full-bleed edge-to-edge 1920x1088 widescreen anime graphic design poster with zero outer border, uniting a richly painted celestial Hatsune Miku illustration with refined champagne-gold star-chart typography.
   A deep velvety midnight-indigo sky fills the entire canvas, woven with delicate hairline champagne-gold astrolabe rings, sweeping orbital ellipses, constellation lines, and drifting golden stardust arcing gracefully from lower-left to upper-right.
   Seated gracefully on the left third in a dreamy three-quarter pose looking toward the viewer, Hatsune Miku wears an exquisite midnight-navy and ivory astronomer cape dress trimmed with gold star embroidery, cradling a glowing glass star lantern while her massive luminous aqua twin tails stream horizontally across the upper canvas like a glowing comet ribbon.
   Tucked naturally into the open right-side star-chart space sits an elegant high-contrast serif display title—STELLAR in champagne gold and NOCTURNE in warm ivory with delicate four-point star glints—balanced by fine celestial rules, a slim gold subtitle, and subtle astronomical coordinate markings.
   Soft warm lantern light from her hands illuminates her face and ivory collar while cool indigo moonlight rims her hair, shadows falling three stops into deep midnight blue; the brightest specular point shines inside the glass star lantern. Eye-level medium shot two paces back, level horizon.
   ```
3. **`C07 深海安魂曲 / ABYSSAL REQUIEM`（`03/03`）**：
   - `文字 01 [-496, 304, -440, 896]`：`DEPTH 3900M // OCEANIC CHART`
   - `文字 02 [-272, -896, 112, -96]`：`ABYSSAL` / `REQUIEM`
   - `文字 03 [144, -880, 272, -112]`：`HATSUNE MIKU • DEEP SEA PHILHARMONIC 39` / `AQUATIC CATHEDRAL SYMPHONY EDITION`
   - `文字 04 [400, -880, 480, -416]`：`初音ミク・深海交響曲`

---

## 四、`BV1ujUkzGEaG` — 汐光与星汐（部分抓取）

- **标题**：`12G显存12步直出1080p！Krea 2怎么炼出惊艳二次元美图？耗时一下午LoRA配方全公开+壁纸大赏`（`2026-12-22`，`04:53`）
- **链接**：https://www.bilibili.com/video/BV1ujUkzGEaG/
- **抓取限制**：未登录触发 B 站登录弹窗，仅能看到简介、前 2 条评论与 `360P` 前约 1 分钟画面（`01:44` / `02:15` 之后配方卡未读到，未见原文提示词）。
- **简介实测参数（12G 显存、零 ESRGAN 放大）**：
  - 底模：`krea2_turbo_fp8_scaled.safetensors`
  - 分辨率：`1920 × 1088` 原生直出
  - 步数 / CFG / 采样器：`12 steps · CFG 1.0 · er_sde + simple`
- **F4 六核配方（简介原文）**：
  - `Krea2_Lumen.safetensors : 0.70`（Bag3l Labo，无触发词）
  - `tekito_midori_k2_c1-st6000.safetensors : 0.42`
  - `z3zz4-k2-5_c1-st6000.safetensors : 0.38`
  - `coria_krea2.safetensors : 0.28`
  - `Yoneyama_Mai_Krea2.safetensors : 0.22`
  - `Krea2_AnimeColor_NeonCrystalArt.safetensors : 0.22`
- **F1 四核配方（简介原文）**：
  - `Krea2_Lumen.safetensors : 0.75`
  - `tekito_midori_k2_c1-st6000.safetensors : 0.40`
  - `z3zz4-k2-5_c1-st6000.safetensors : 0.35`
  - `Krea2_AnimeColor_NeonCrystalArt.safetensors : 0.28`
- **简介与置顶评论要点**：
  - `Krea2_Lumen` 不吃素净词，需写彩绘玻璃、蕾丝薄纱、水晶折射、丁达尔逆光、水光等透光材质词。
  - `Turbo CFG 1.0` 正向禁写 `no xxx / zero xxx`（作者踩坑：写 `no halo` 反噬出光环）。
  - 作者回复热评：`说实话确实有点轮椅，画什么角色只要不是太复杂都很漂亮，虽然可能没有复杂构图就是了`。

---

## 五、`BV1FLmZzNEhg` — 库不空_（部分抓取）

- **标题**：`Krea2配方大合集来啦！！`（`2026-12-17`，`01:17`）
- **链接**：https://www.bilibili.com/video/BV1FLmZzNEhg/
- **抓取限制**：未登录即触发 `登录立享高清画质` 弹窗，仅可见简介、前 2 条评论及小窗缩略帧（权重数值、其余卡片与提示词不可读；简介指向外部夸克网盘未访问）。
- **简介要点**：原图带元数据存于简介夸克网盘，照抄 LoRA 组合/权重/触发词/采样参数复现。
- **缩略帧部分可读卡片（`厚涂氛围`）**：
  - 可见 LoRA 名：`k2-void`、`n87_lora_v1`、`velnart_fantasy`、`rosen_trial_v1`、`Krea_2_in_real`、`starshadowmagician`（数值因分辨率不可读）
  - 可见参数：`krea2_turbo_fp8`、`er_sde + simple`、`CFG 1.0 / Rescale 1.0`、`1024 x 1536`
