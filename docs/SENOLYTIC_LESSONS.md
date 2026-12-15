# Senolytic negative result — transferable evaluation-design lessons

**TL;DR**: Our senolytic prediction benchmark (navitoclax / dasatinib+quercetin /
fisetin vs. GSE173879 senescent-cell cohorts) failed — predictions were mildly
*anti*-correlated with ground truth (v2 Ensembl mapping: rho = −0.066 / −0.112 /
−0.087 across the three pairs, n ≈ 2,500). The failure is *diagnostic*, not
incidental: perturbation predictors such as OrbitCell predict **within-cell
expression responses**, while the senolytic ground-truth object is dominated by
**which cells survive the drug**. Three transferable evaluation-design
principles follow (中文对照见文末).

## Lesson 1 — Match the prediction object to the measured compartment

**Principle.** Before scoring a perturbation predictor, ask what physical object
the ground truth measures. If the intervention *changes cell composition*
(kills, recruits, or transdifferentiates subpopulations), a whole-population
expression signature is a **composite** of (composition shift) × (within-cell
response) — and a within-cell predictor can only ever explain the second factor.

**What happened here.** Senolytics clear senescent cells, so the post-treatment
signature is mostly "who remains", not "how survivors respond". Our
senolytic-specific check confirmed a post-clearance composition shift
(`results/senolytic/composition_shift.json`); the same principle was quantified
at **49% composition share** on the independent rejection-axis cohort (GSE224445,
README finding #3), where the earlier "96% expression" pilot was shown to be a
staining artifact.

**Do instead.** Evaluate on sorted/purified populations, deconvolve composition
before scoring, or construct composition-aware ground truth. A predictor scored
against a composite object will look wrong even when its within-cell component
is right.

## Lesson 2 — The compensatory arm is part of a drug's fingerprint; encode it

**Principle.** Drugs act on networks, not targets. A benchmark should check both
the **target arm** and the **compensatory arm**, plus a pre-registered
**pharmacological anchor**: at least one gene whose truth direction is known
from the drug's mechanism, checked *before* any scoring.

**What happened here.** OrbitCell systematically predicted anti-apoptotic
compensation (BCL2L1 ↑) where navitoclax truth showed flat BCL2L1 with BAX ↑ —
on treatment cohorts *and* on healthy proliferative baselines
(`results/senolytic/healthy/`). Navitoclax is a BCL2/BCL-xL inhibitor: under
target engagement BCL2L1 should fall or stay flat, never rise. The model's drug
knowledge appears keyed to the target *name*, not the network consequence.

**Do instead.** Gate all scoring on the anchor. If the anchor fails, report the
failure as a model finding — do not tune the scoring pipeline until the anchor
passes.

## Lesson 3 — A negative result needs a mechanism before it needs a leaderboard

**Principle.** An anti-correlation between prediction and truth is not a ranking
datum until you know **which object mismatch** produced it. Decompose first
(mapping artifacts? composition vs. expression? target arm vs. compensatory
arm?), then score.

**What happened here.** v1 scoring (symbol mapping lost 47% of rows) and v2
scoring (Ensembl dual mapping, 99.2% coverage) produced *equally negative*
correlations — ruling out mapping artifacts. Three converging diagnostics
(rho ≈ 0 across mappings; BCL2L1 anchor inversion; composition-dominant truth
object) together converted "the model is bad at senolytics" into "the prediction
object is misaligned for this intervention class".

**Do instead.** For every negative benchmark result, publish the decomposition
that explains it — that is what makes the result reusable by the next evaluator.

---

## 中文对照

**结论先行**：senolytic 预测基准失败了——预测与真值弱反相关（v2 Ensembl 映射：
三对 rho = −0.066 / −0.112 / −0.087，n ≈ 2,500）。失败是**诊断性的**而非偶发的：
OrbitCell 这类扰动预测器预测的是**细胞内表达响应**，而 senolytic 真值对象由
**哪些细胞在药后存活**主导。以下三条为可迁移的评估设计原则。

**原则一 · 预测对象必须对准测量区室**：干预若改变细胞组成（杀伤/招募/转分化
亚群），全群体表达签名 = 组成位移 × 细胞内响应的复合物，胞内预测器只能解释
后者。本次：senolytic 清除衰老细胞，处理后签名主体是"谁还在"而非"幸存者怎么
响应"（`results/senolytic/composition_shift.json`）；同一原理在独立排斥轴队列
（GSE224445）被定量为 **49% 组成占比**（README 发现 #3）。替代方案：分选群体
验证 / 先去卷积再打分 / 构建组成感知真值。

**原则二 · 补偿臂是药物指纹的一部分，必须编码进基准**：药物作用于网络而非靶点；
基准应同时检查靶点臂与补偿臂，并预注册**药理锚**——至少一个方向可由药物机制
预知的基因，打分前先过锚。本次：模型系统性预测抗凋亡补偿（BCL2L1↑），而真值
BCL2L1 平、BAX↑——处理队列与健康增殖基线同样如此（`results/senolytic/healthy/`）；
navitoclax 是 BCL2/BCL-xL 抑制剂，靶点 engaged 时 BCL2L1 应降或平。替代方案：
锚失败即如实报告为模型发现，不得为过锚而调打分管线。

**原则三 · 负结果先要机制，再谈排名**：反相关在弄清"哪个对象错位"之前不构成
排名依据；先分解（映射伪影？组成 vs 表达？靶点臂 vs 补偿臂？）再打分。本次：
v1（符号映射丢 47% 行）与 v2（Ensembl 双映射 99.2% 覆盖）同样负相关 → 排除
映射伪影；三条独立诊断（跨映射 rho≈0 / BCL2L1 锚反转 / 组成主导的真值对象）
共同把"模型不擅长 senolytic"转为"该干预类别的预测对象错位"。替代方案：每个
负结果都发布解释它的分解——这才让结果对下一个评测者可复用。

---
*Derived from: `results/senolytic/` (scores, truth deltas, composition shift,
healthy baselines), the E2 decomposition (`results/decomposition_postop.json`),
and the methodology audit trail in `deputy_pipeline/CHANGES.md`.*

## Addendum (2026-12-16): composition-aware re-scoring did NOT rescue the prediction

Lesson 1 remains the right *practice* — but on this dataset it does not change
the verdict. Rebuilding the navitoclax truth as within-compartment deltas
(six a-priori state panels, argmax typing, no treatment-label leakage)
re-weighted by vehicle proportions leaves every rho unchanged: mean Δ = −0.004
across the three pairs, while our independent pipeline reproduces the published
bulk rhos to three decimals. Composition shift in these cohorts is itself mild
(largest proportional change ≈ 0.05–0.07). The negative result therefore
upgrades to a stronger claim: the model misses the drugs' *within-cell*
transcriptional response. The BCL2L1 pharmacological anchor inversion remains
the model-side fingerprint. Data: `results/senolytic/b1_composition_aware/`
(README finding #4 and the sixth self-correction).

中文增补（2026-12-16）：Lesson 1 的"组成感知真值"仍是正确的评估实践，但在本
数据集上不改变结论——同型内 delta + veh 比例重加权后 rho 纹丝不动（三对平均
Δ≈−0.004；独立管线把已发布数字复现到第三位小数），且这些队列的组成位移本身
温和。负结果升级为更强命题：模型未学到药物的胞内转录响应；BCL2L1 锚反转仍是
模型侧指纹。数据见 `results/senolytic/b1_composition_aware/`。
