# 方法学总纲（METHODS · 草稿 v1）

> 撰写：Hy（副 agent）· 2026-12-11 · 供主会话验收后入 GitHub 包
> 纪律：每条口径均与本机已存脚本／JSON 实际实现对拍；凡对拍不到的写「未找到」，不凭记忆补。
> 文末附「对拍清单」，逐条列出口径 → 代码文件:行 / 产物 JSON。

---

## ⓪ 方法学铁律（2026-12-11 W4a 正对照后新增，最高优先级）

> **解读任何新端点（endpoint）的预测结果之前，必须先跑该端点的正对照（positive control）。**
> 没有正对照的端点输出一律不得进入生物学判读。

- 来源：W4a 用 IFNG 单药跑 `trajectory` 端点做正对照，实测抓出一个此前误判的伪影——
  IL-27「120h 起耐受面占优」实为**端点公共吸引子伪影**，非 STAT3 臂觉醒。证据：
  1. GBP1@168h/240h = **−0.616**，在 IL-27 / IL-27+TGFB1 / IFNG 三条件下**完全相同**；
  2. `il27 × ifng` 逐时点全面板 rho = **0.835~0.963**（6h 起）——模型把 IL-27 走成
     「弱化的 IFNG 样路径」，无 IL-27 特异时序结构；
  3. 240h 终态跨条件 rho = **0.886~0.954**，且 ≈ **−basal profile**（高基线基因如
     GBP1 向表达地板回归，delta ≈ −basal，与扰动无关）。
- 修正后的 trajectory 端点使用边界：**只信 ≤72h**（早段 GBP1/IFIT3 峰-衰减动力学正确）；
  **≥120h 不可用**；CXCL10 的 trajectory-vs-predict 端点分歧并入同一注记。
- IL-27 维持 **B+（情境依赖）** 评级，依据 = predict 端点的 T1/盲筛/逆推证据 + 文献双面性，
  **不依赖 trajectory 晚期窗口**。
- 推论：每个新端点上线前先跑一个「机制已知、动力学有教科书预期」的正对照
  （本例 IFNG→ISG 峰后衰减），确认端点在该情境下行为可信，再解读未知扰动。

### ⓪.5 闭源云模型的确定性与静默漂移（2026-12-11 W5 新增，独立方法学发现）

**predict 确定性的完整表述 =「同刻确定、跨天漂移」。**
- 同刻确定：同一输入 repeat（`il27` vs `il27_rep`）全面板逐时点 delta **逐字相等**，
  max_abs_diff = 0.0，Spearman pooled = 1.0（`score_il27.json`）——同一时刻完全确定。
- 跨天漂移：OrbitCell 闭源后端在 2026-12-10 → 12-11 之间**静默更新**，同一输入
  （IFN-gamma，predict 参数逐字一致）响应向量系统性改变：
  - IFIT3 delta **0.588 → 0.315**（−0.273）、RSAD2 0.513 → 0.289、GBP1 **0.613 → 0.432**（−0.182）；
  - 1324 基因中 **495 个逐字相等**，主效基因系统性偏低——非随机噪声，是版本差异。
  - 由此：`t2v3_blindscreen.json` 旧 corr 无法用新后端复现（IFN-gamma 0.254 → 0.316），
    1e-6 逐位对拍前提被证伪。
- 发现方法（可复用）：① 存档一份 full 向量；② 隔日逐字复刻同一 predict payload 重跑；
  ③ 向量逐基因 diff + 关键基因 corr 对拍；④ 排除 key/UA/full-light 端点差异后归因版本漂移。
- 影响与处置：所有新产物版本标注 `backend-20261211`；旧盲筛结论加
  `as-of backend-1210` 限定；步 0 检验 headline 因子——IL-10 稳（+0.494→+0.502，
  T1「OC 胜 CG」无恙），TGFβ1 翻转（+0.087→−0.031）；见 `results\drift_table.json`。
- **漂移的科学注记（主会话定性，2026-12-11 W5 收官）**：
  1. **幅度与秩相关可反向移动**——IFNγ 主效基因幅度被砍半（IFIT3 0.588→0.315、
     GBP1 0.613→0.432）但秩相关**反升**（corr_TOT_BPAR 0.254→0.316）：整体表达强度
     缩小不改变（甚至改善）跨基因排序一致性。因此"漂移=全面变差"是错误直觉。
  2. **漂移影响≈因子特异**——弱信号因子被漂移噪声主导（TGFβ1 0.087→−0.031，翻号；
     组合 IFNG_IL10 0.266→0.111），强信号因子稳健（IL-10 +0.494→+0.502）；
     6 个存档因子向量逐字相同数 286~502/1324，差异集中在主效基因。
  3. **审稿人必问答**：「后端更新后你的排名还成立吗？」——**榜首梯队成立
     （top10 重叠 7/10、三强 IL-15/IL-12/IFNα1 不变），逐因子强度有漂移**；
     结论依赖的若是强信号因子/组合机制则稳健，若是弱信号单因子盲筛则需注明脆弱性。
- 负责人问题清单最优先项新增：模型有无版本号 / 版本固定 / 变更日志？免费层是否锁版本？
  有无历史版本推理端点？附 IFNG 新旧向量对比实证（IFIT3 0.588→0.315 一行即可）。
- 科普/审稿卖点：「闭源虚拟细胞 API 会静默漂移——我们如何发现并定量了它」，
  比单一结果矩阵更具方法学价值。

---

## ① 真值构建

### 1.1 Parse mini 字典（87/90 口径）
- 数据源：`theislab/HumanCytokineDict` 的 mini CSV 本地副本
  `C:\cellgemma_runtime\parse_truth\human_cytokine_dict_mini.csv`（77.9 MB）。
- 实测对拍：371,424 行；`cytokine` 列唯一值 **87** 种；`celltype` 列 24 种；
  `contrast` 列为空字符串。
- 87/90 的含义：原数据集描述为 **90 种**细胞因子，本研究使用的 mini 版本
  收录其中 **87 种**，全部纳入筛查（出处 `gen_report2.py:247`、
  `archive_scripts.py:67`）。盲筛另加 TGF-beta1 共 88 条（`t2v3_blindscreen.json`
  实测 88 键）——即「87 因子 + TGFβ1」。
- 每行字段：`index, gene, log_fc, logCPM, F, p_value, adj_p_value, contrast,
  celltype, cytokine, num_donors, ...`（`csv.DictReader` 实测）。

### 1.2 GSE224445 方向文件（TOT−BPAR / TOT−STA 盲测方向）
- 数据：`D:\zai workplace 1\downloads\GSE224445\` 四 bead
  `GSM702246{6,7,8,9}_Bead{0..3}_Combined_SCMC_DBEC_MolsPerCell.csv.gz`
  + 对应 Sample_Tag_Calls.csv.gz；BD 399 基因免疫面板。
- 细胞类型：AbSeq 20 种表面标志抗体测序分型；供者标签映射
  `DONOR_MAP`（BPAR1-4 / STA1-4 / TOT1-4），见 `t2v3_blind.py:26-34`。
- 基因符号：BD panel FASTA `GSE224445_BD_panel.fasta.gz` 的
  `>symbol|accession|...` → `ACC2SYM` 映射（`t2v3_blind.py:37-43`）。
- 伪bulk：每 (bead, donor) 对 mRNA 列求和 → `log1p(sum/sum*1e4)`；
  再按前缀 `TOT/BPAR/STA` 组内取均值。
- **方向定义**：`d_tot_bpar = mean(TOT) − mean(BPAR)`，
  `d_tot_sta = mean(TOT) − mean(STA)`（`t2v3_blind.py:88-89`）。
  产物 `t2v3_blind_truth.json`：346 基因，`tot_bpar_full` / `tot_sta_full`
  两向量（实测各 346 键）+ `genes` 列表。

### 1.3 各队列组均值 delta（排序后前减后取负 → 对齐标签轴）
- 通用约定（来自 `cohort_expand.py`）：键 `"A|B"` 的值 = `mean(A) − mean(B)`。
- v4 方向修正（`gpl8798_symdelta_v4.py`）：审计发现 v3 多个轴名相对上述约定
  反号，v4 逐轴取负修正：
  - GSE47755（GPL8798）三轴：`TOL-STA = −(STA|TOL)`、`TOL-CR = −(CR|TOL)`、
    `STA-CR = −(CR|STA)`（`delta_symbol` 存修正值，`negated=true`）。
  - GSE22229：`TOL-SI = −(SI|TOL)`；`HV-SI` 用正确键 `HV|SI` 不取负。
  - GSE28842：`TOL-NonTOL = −(NonTOL|TOL)`。
  - GSE217762（Azim Tol−SoC）、GSE224445（TOT−BPAR）不取负。
- 产物：`results\cross_cohort_matrix_v4.json`（28 对两两 Spearman + n）。
  锚点验收：BANK1 +0.66、MS4A1 +0.433、IGH@ +0.411（符号正确）。
- 关键修正注记：`GSE224445_TOT-BPAR × GSE22229_TOL-SI` 的 rho
  由 v3 的 **−0.421** 修正为 v4 的 **+0.421**；
  `GSE22229_TOL-SI × GSE22229_HV-SI` 由 −0.563 → +0.563。

---

## ② 计分口径

### 2.1 Spearman 共享基因
- 两向量按**符号交集**对齐后 `scipy.stats.spearmanr`；报 n=共享基因数。
  实现：`senolytic_score.py`、`score_il27_trajectory.py`、`t2v3_blind.py:204`。
- 常向量（如 t=0h 全 0）rho 记 None 并标 reason=`constant vector`
  （`score_il27_trajectory.py:full_panel_rho`）。

### 2.2 臂定义
- **STAT1/ISG 臂（7 基因，IL-27 时序窗 v2 口径）**：
  `{CXCL9, CXCL10, CXCL11, GBP1, IFIT3, CD74, HLA-DRA}`
  （`score_arm_v2.py:STAT1_ARM`；面板 7/7 命中）。
- **耐受臂 v2＝髓系清扫程序（11 基因）**：
  `{F13A1, CD163, MERTK, MARCO, EDNRB, HMOX1, IL1R2, CR1, AOAH, CD5L, MRC1}`
  （`score_arm_v2.py:TOL_ARM_V2`，面板 10/11 命中；本项目公共真值+临床文献+
  模型三方收敛方向）。
  - 历史注记：早期 7 基因耐受臂 `{IL10, SOCS3, CD274, IL21, LAG3, MAF,
    FCGR2B}` 在 OC 1324 面板仅 CD274 命中（1/7），其「48h 翻转」经主会话
    v2 臂复核为 CD274 单点伪影，已弃用于窗口判定（`score_il27_trajectory.py`
    保留该口径作 legacy 对照）。
- 臂均值 = 面板内基因 delta 的算术均值，报实际入算基因数。

### 2.3 占比位移（阈值占据率）+ Mann-Whitney（任务 F）
- 每细胞程序分 = 该细胞在程序基因集上 `log1p(CP10k)` 的均值；
  程序集：`ECM={COL1A1,FN1,SPARC,LOX,THBS1}`、
  `Mito=all MT- genes(37)`、`Apoptosis={BAX,BIK,PMAIP1,BBC3,NOXA=PMAIP1,PUMA=BBC3}`。
- 阈值占据率：以 **veh 组 p75** 为阈值，分别算 veh/nav 中分数 > 阈值的细胞占比，
  `frac_shift = frac_nav − frac_veh`（`composition_shift_gse173879.py`）。
- 差异检验：`scipy.stats.mannwhitneyu(veh_scores, nav_scores)`。
- 实测：三对 ECM 占比位移 −0.172 / −0.163 / −0.122，p 1e-28 级
  （`results\senolytic\composition_shift.json`）。

### 2.4 两水平分解（组成 vs 表达）
- 公式（对拍 `decompose_gse224445.py:153-163`、`decompose_gse276742.py`）：
  - `comp = Σ_t (f_A,t − f_B,t) × (mu_A,t + mu_B,t) / 2`
  - `expr = Σ_t f_pool,t × (mu_A,t − mu_B,t)`，其中 `f_pool,t = (f_A,t + f_B,t)/2`
  - `f_g,t` = 组 g 中类型 t 的细胞占比；`mu_g,t` = 组 g 类型 t 的平均表达向量。
- 方差占比：`composition_pct = var(comp) / (var(comp)+var(expr)) × 100`。
- 实测：GSE224445 先导 96%（CD14 染色坑，数字不可信）；
  GSE276742 排斥轴 PostOP-BPR vs PostOP-Non **49.0%**、次轴 Non 组
  PreOP−PostOP 11.2%（`decomposition_postop.json` / `decomposition_prepost.json`）。

---

## ③ 管线工具

### 3.1 oc_wire_upload 双映射
- 词表：`orbitcell_crossval\vocab_mrna.json`（zstd 压缩，magic `28 b5 2f fd`）。
- `load_vocab_full()` 返回 `(sym2i, ens2i, count)`；ENS 键去版本号
  （`ENSG00000123456.5 → ENSG00000123456`）。
- `map_features(names, sym2i, ens2i)`：ENS 前缀走 ens 词表，其余走符号词表
  （大小写不敏感）；同 idx 多列由调用方对值取均值；返回 `(fids, agg, stats)`。
- 覆盖度教训：旧符号列基线表达覆盖 54.9%/90.9%，v2 Ensembl-ID 列
  88.7%/99.2%（`results\senolytic\v2\coverage_stats.json`）。

### 3.2 oc_trajectory（时序预测）
- 端点 `POST /v1/trajectory/forecast`，preset 模式纯 JSON：
  `{hours, time_steps:2, top_k_dynamic:15, return_full_panel:true,
   response_format:"wire", compact_wire:true, actions, preset_name:"pbmc"}`。
- hours 范围 0–240；wire → `decode_matrix_wire` → matrix[n_tp, n_genes]；
  delta = 各时点行 − 0h 行（`C:\cellgemma_runtime\oc_trajectory.py`）。
- IL-27 三发 + IFNG 正对照：`results\il27_trajectory\*.json`，9 时点×1324 基因。

### 3.3 三 key 轮换
- key 文件 `C:\cellgemma_runtime\orbitcell_keys.txt`（3 把，脚本自读，
  明文不进任何交付物）。key1 日配额已烧尽，现用 key2/key3。
- `oc_trajectory.traj_forecast` 用 `list(keys)[-2:]` 取末两把；
  `predict_upload` 用 `random.shuffle(order)` 后 `order*2` 两圈。
- 限流按 key 不按 IP；429 时 sleep 90s（trajectory）/ 90s 或 600s（predict）。

### 3.4 normalize 三档 + log2chip
- `normalize_matrix(rows, symbols, mode)`（`oc_wire_upload.py:206-229`）：
  - `none`：输入已是目标尺度（如造好的 log1p-CP10k 基线）不处理。
  - `cp10k`：先用**全部输入基因**做 CP10k 行归一 → log1p → 再切到映射列。
  - `log2chip`：先 `2^x` 反变换回线性强度，再走 cp10k。
  - `jensen`：CP10k → NB-Jensen 解析校正 `E[log1p(CP10k_sc)]`
    （`nb_jensen_expected_log1p`，s_quantum=4.5, r_disp=1.2）。
  - 非法档抛 `ValueError("normalize 仅支持 none/cp10k/log2chip/jensen")`。

---

## ④ 已知边界

1. **面板覆盖**：OC 面板 1324 基因；TOL 早期 7 臂仅 CD274 命中 1/7；
   v2 髓系清扫臂 10/11；senolytic 映射旧符号列覆盖 54.9%、v2 ENS 列 99.2%。
   不在面板的基因其 delta 记 None，臂均值只对面板内基因取。
2. **n 差异**：各轴共享基因数差异大（GSE224445 两轴 n≈325-346、
   GSE47755 n≈227-4381、GSE22229/GSE28842 probe 级 n≈17958-22189）。
   跨轴比较必须带 n；probe 级轴（GPL570）与符号级预测无法直接对齐。
3. **平台混杂**：GSE47755 用 GPL8798（数字型探针，非 Affymetrix HuGene；
   映射来自平台表 `GENE_SYMBOL`）；GSE22229/GSE28842 用 GPL570（Affymetrix
   HG-U133 Plus 2.0，轴为 probe ID）；跨队列矩阵仅在同一符号空间内可比。
4. **viability 语义未知**：predict/trajectory 返回的 `viability` 字段语义
   未经负责人确认（负责人问题清单第 ⑤ 项），不用于任何判定。
5. **确定性（同刻确定、跨天漂移）**：`il27` vs `il27_rep` 全面板逐时点 delta 逐字相等
   （max_abs_diff=0.0，Spearman pooled=1.0）= 同刻完全确定；但闭源后端跨天静默更新，
   IFN-gamma 同参数重跑 IFIT3 0.588→0.315/GBP1 0.613→0.432（详见 ⓪.5）= 跨天漂移。
   旧结论加 `as-of backend-1210`，新产物标 `backend-20261211`。
6. **OOD 边界**：senolytic 药物轴在 OOD 衰老基线失败，主因=真值对象错位
   （组成位移，任务 F），叠加药理方向反转；映射覆盖度为次要方法学注记。
   W4b 健康基线对照显示 BCL2L1/BCL2 在健康态亦 ↑（+0.180/+0.068），
   提示反转系统性（定性归主会话）。

---

## 对拍清单（口径 → 实际实现）

| 口径 | 代码/产物出处 | 实测值 |
|---|---|---|
| 87/90 | `human_cytokine_dict_mini.csv`; `gen_report2.py:247` | 87 种，24 celltype，371424 行 |
| TOT−BPAR 方向 | `t2v3_blind.py:88-89`; `t2v3_blind_truth.json` | 346 基因；IFNG 重算 rho=0.254/n=104 与盲筛一致 |
| 组均值 delta 取负 | `cohort_expand.py`; `gpl8798_symdelta_v4.py` | −0.421→+0.421；−0.563→+0.563 |
| STAT1 臂 7 基因 | `score_arm_v2.py:STAT1_ARM` | 7/7 面板命中 |
| 髓系清扫臂 v2 11 基因 | `score_arm_v2.py:TOL_ARM_V2` | 10/11 面板命中 |
| 占比位移 | `composition_shift_gse173879.py`; `composition_shift.json` | ECM −0.172/−0.163/−0.122, p~1e-28 |
| 两水平分解 | `decompose_gse224445.py:153-163`; `decompose_gse276742.py` | 96%(坑)/49.0%/11.2% |
| 双映射 | `oc_wire_upload.py:87-99`; `v2\coverage_stats.json` | 54.9%→88.7%(行), 90.9%→99.2%(表达) |
| trajectory | `oc_trajectory.py`; `il27_trajectory\*.json` | 9tp×1324 基因, 4 发全成 |
| 三 key 轮换 | `oc_trajectory.py:55`; `oc_wire_upload.py:266-269` | key1 死, key2/3 |
| normalize | `oc_wire_upload.py:206-229` | none/cp10k/log2chip/jensen |
| 确定性 | `score_il27_trajectory.py` | max_abs_diff=0.0, pooled rho=1.0 |
| W4b 健康基线 | `navitoclax_healthy_baseline.py`; `healthy\healthy_report.json` | BCL2L1 +0.180, BCL2 +0.068 |
| 端点正对照铁律 | `results/il27_trajectory/ifng_ctrl.json`; `score_il27.json` | GBP1@168/240=-0.616三条件同值, il27×ifng rho 0.835~0.963, ≥120h不可用 |
| 确定性完整表述 | `score_il27.json`; `results/drift_table.json`; ⓪.5 | 同刻 max_diff=0.0 / 跨天 IFIT3 0.588→0.315; IL-10稳0.494→0.502, TGFβ1翻转0.087→-0.031 |
