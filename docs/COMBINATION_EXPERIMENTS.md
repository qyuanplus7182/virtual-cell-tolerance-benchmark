# Combination experiments (round 2, 2026-12-15/16)

Round 2 extends the single-factor benchmark (T1/T2) into the **combination
space**: tolerance-factor pairs, an unseen-factor probe, an unseen drug-drug
combo, and a 72-hour kinetics check. All runs use the public OrbitCell API
(standard caliber: `hours=24` unless stated, paired_control, top_k=1324,
pbmc preset; the 72h probe uses `hours=72` — the caliber already used by the
senolytic pipeline). Backend discipline: positive control first; same-moment
self-repeat for determinism. Across 2026-12-11→12-16 **every vector was
bit-identical for six consecutive days** (including all combos).

Headline: **the combination space is non-linear, and the response panel bounds
what can be asked.** Four "silent singles" (TGFB1, IL37, NMN, rapamycin) are
near-null alone but several become strong only in combination.

## A1 — tolerance matrix (pairs)

| Question | Answer |
|---|---|
| TGFB1+IL10 (tol+tol): does TGFB1 dilute the IL10 program? | No — program preserved (global ~IL10 = +0.402); BANK1 even rises (+0.148 vs −0.007 under IL10 alone) |
| TGFB1+IFNG (tol+attack): does TGFB1 soften the attack? | No — it **amplifies** it: ATTACK-axis mean 0.175 → 0.418 (~2.4×); IFIT3 0.315→0.865 |
| IFNG+IL10 (attack+tol): who wins? | **IL10 wins** (global ~IL10 = +0.568; the interferon axis goes negative, GBP1 −0.616) — the opposite of the retired local CellGemma's verdict |

Data: `results/a1_tolerance_matrix/`. Platform limit discovered: the API
accepts **1–2 perturbation actions per query** (vendor error message archived
in `results/a1_tolerance_matrix/triple_422_evidence.json`) — the triple
question is unaskable on the public API.

## A2 — IL37 blind-spot probe

`IL-37` (hyphenated) is rejected; the HGNC-style `IL37` works. IL37 alone is a
near-null vector at 24h (all panels |mean| ≤ 0.03) and **neutral in the
IL37+IFNG combo** (attack shift +0.024) — unlike IL10 (suppresses attack) and
TGFB1 (amplifies attack). Tolerance-factor typing: **IL10 = suppressor,
TGFB1 = amplifier, IL37 = blind spot**. Data: `results/a2_il37/`.

## B1 — composition-aware re-scoring of the senolytic negative result

Rebuilt the navitoclax truth as **within-compartment deltas** (six a-priori
state panels, argmax typing with no treatment-label leakage) re-weighted by
vehicle proportions — removing the composition degree of freedom by
construction. Our independent pipeline reproduces the published bulk rhos to
three decimals; the re-weighted truth moves rho by **Δ ≈ −0.004** (nothing).

Verdict: composition is **not** the sufficient explanation of the senolytic
negative result — the model misses the drugs' *within-cell* transcriptional
response itself (the BCL2L1 anchor inversion stands). This upgrades the
negative result (see the sixth self-correction in the README) and adds a
counter-example to `docs/SENOLYTIC_LESSONS.md` Lesson 1. Data:
`results/senolytic/b1_composition_aware/`.

## B2 — NMN × rapamycin (unseen drug-drug combo)

NMN is not in the catalog; the API accepts catalog-external drugs via an
`action.smiles` field (NMN structure: NCI CIR, CAS 1094-61-7). Findings:

- **The pbmc response panel is immune-focused**: autophagy genes 0/8,
  ribosomal 0/5, NAD-pathway 0/10 present → the rapamycin pharmacological
  anchor (autophagy↑/ribosome↓) is **untestable** in this preset (panel-scope
  problem, not an anchor failure).
- NMN shows real dose dependence (1 µM vs 500 µM: Spearman 0.678).
- The **NMN+rapamycin combo is strongly non-additive**: it resembles neither
  single (global ~rapamycin = 0.249) and carries the largest displacements of
  the whole study (GRB10 +0.74, LYN −0.67, GBP1 −0.62, IFIT3 −0.59) with an
  anti-interferonomic direction. Labeled **"model prediction"** — off-distribution
  input, no ground truth to check against. Data: `results/b2_nmn_rapamycin/`.

## D72 — 72-hour dynamics

Same four conditions at `hours=72` (determinism at the 72h caliber verified by
self-repeat, 1324/1324):

- IL37@72h is still null → **blind spot confirmed** (not slow kinetics);
- IL37+IFNG stays IFNG-dominant (ρ vs 24h = 0.90);
- NMN alone stays weak;
- the NMN+rapamycin emergent phenotype **persists and amplifies**
  (max |Δ| 0.742 → 1.156, ρ vs 24h = 0.911) — not a 24h fluke.
  Data: `results/dynamics72/`.

## 摘要（中文）

第二轮五实验把基准推进到组合空间。核心结论：①组合空间严重非线性——TGFB1 单独
沉默却放大 IFNG 攻击 2.4×，IL10 单独压制干扰素轴并在共处理中胜出，IL37 在 24h/72h
都是盲区，未见组合 NMN+雷帕霉素涌现任何单药都没有的 anti-interferonomic 表型
（72h max|Δ|=1.156，且随时间增强）；②pbmc 响应板是免疫聚焦的，代谢/自噬问题
超纲（雷帕霉素药理锚不可测）；③B1 组成感知复测表明组成混淆不是 senolytic
负结果的充分原因——负结果升级为"胞内响应本身未被捕获"（README 第六次自我修正）；
④平台硬限制：API 每查询仅 1–2 个扰动，三联不可问；目录外药物可经 `smiles`
字段直发。数据在 `results/` 各子目录，逐实验裁决书（*_adjudication.json）
与数据同放。

## Platform limits (see also)

The two hard platform boundaries established while running this round — the 1–2 action cap and the response-panel scope with the twice-failed custom-baseline route — are documented in [docs/PLATFORM_LIMITS.md](PLATFORM_LIMITS.md). Data: `results/e1_fullpanel/`, `results/e2_parse_baseline/`.

## 平台边界（中文）

本轮实验中确立的两条硬边界（1–2 个扰动上限；响应板范围与两次失败的自定义基线路线）详见 [docs/PLATFORM_LIMITS.md](PLATFORM_LIMITS.md)，数据在 `results/e1_fullpanel/` 与 `results/e2_parse_baseline/`。
