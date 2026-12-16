# Known platform limits (OrbitCell public academic API)

Two hard boundaries were established experimentally (Dec 15–16, 2026). They
bound what conclusions this benchmark can draw, and they are as much a part of
the results as the positive findings. 中文对照见文末。

## Limit 1 — at most 2 perturbation actions per query

`POST /v1/perturbation/predict` accepts 1 or 2 `actions`. Three-factor
questions (e.g., TGFB1+IL10+IFNG) return HTTP 422 with the vendor message
*"OrbitCell supports 1 or 2 simultaneous perturbation actions per query."*
(re-confirmed with reordered actions). Evidence:
`results/a1_tolerance_matrix/triple_422_evidence.json`.

Consequence: multi-factor synergy can only be probed pairwise; the A1 matrix
answers its questions through the three pairs, not the triple.

## Limit 2 — the response panel bounds the askable questions

Each preset returns a fixed response panel. Measured via `GET /v1/presets`:
`jurkat`/`k562`/`hepg2`/`rpe1` = 2000 genes, `pbmc` = **1324** genes. In
preset mode the panel is a hard cap: `top_k` above 1324 still returns 1324
(probed at 5000/50000), and `return_full_panel=true` returns only a ~40-gene
summary.

The pbmc panel is immune-focused. Measured hit rates (B2, `results/b2_nmn_rapamycin/`):
autophagy **0/8**, ribosomal **0/5**, NAD-pathway 0/10, plasma-cell anchors
(MZB1/CD79A/VPREB3) absent. Consequences:

- the rapamycin pharmacological anchor (autophagy↑/ribosome↓) is **untestable**
  in preset mode — reported as untestable, not failed;
- NAD/metabolic and plasma-cell questions are out of scope.

## Limit 3 (tested twice) — custom-baseline (wire) predictions are not reliable

The wire-upload route (custom baseline via `matrix_wire`, full-transcriptome
deltas) *can* return ~19k-gene predictions, but it fails quantitative positive
controls with **two independent baselines**:

| Baseline | IFN-γ vs Parse consensus | IL-10 vs Parse consensus | Preset reference |
|---|---|---|---|
| pbmc3k bulk, hg19 (E1) | qualitative ISG pass, vector not retained | **0.155** (n=3,818) | 0.49–0.59 |
| Parse logCPM (E2) | **0.12** (n=4,602), max\|Δ\| 0.244 | **0.168** (n=4,717) | 0.49–0.59 |

The wire route is also baseline-sensitive: IFN-γ produced a textbook ISG
program on the E1 baseline and almost nothing on the E2 baseline. Verdict:
weak alignment is a property of the wire inference path, not of baseline
choice — **answers from custom-baseline runs are unreliable and were not used
for any conclusion**. The panel-scope questions (rapamycin anchor, NMN NAD
program, plasma-cell anchors) therefore remain unaskable on this platform
unless the vendor ships a full-panel preset or a validated custom-baseline
calibration. Data: `results/e1_fullpanel/`, `results/e2_parse_baseline/`.

Positive note: within preset mode, responses were **bit-identical for six
consecutive days** (2026-12-11 → 12-16, positive-control-first discipline),
so everything published in the preset panel is on solid ground.

## 平台已知边界（中文对照）

**边界一：每次查询最多 2 个扰动**。三因子问题返回 422（供应方原话存证），
多因子协同只能两两探查（A1 矩阵因此以三对组合作答）。

**边界二：响应板决定可问的问题**。pbmc 预设硬上限 1324 基因（top_k 调到 5 万
仍封顶；return_full_panel 只回 ~40 基因汇总）；面板免疫聚焦——自噬 0/8、
核糖体 0/5、NAD 通路 0/10、浆细胞锚缺席 → 雷帕霉素药理锚"不可测"（如实区分
于"失败"），NAD/代谢与浆细胞问题超纲。

**边界三（两次独立验证）：自定义基线（wire）预测不可靠**。两条截然不同的
基线（pbmc3k bulk / Parse logCPM）均未通过定量正对照（0.155 与 0.12/0.168，
preset 参考 0.49~0.59），且 wire 输出高度基线敏感。**任何结论不使用
wire 模式结果**；板覆盖问题在本平台保持"不可问"。

正面结论：preset 模式内 2026-12-11→12-16 连续六天逐位零漂移（正对照先行
纪律），板上发表的全部数字地基稳固。
