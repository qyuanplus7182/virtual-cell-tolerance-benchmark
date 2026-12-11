# W5 上线自检失败 · 后端向量漂移诊断（2026-12-11）

> 状态：**暂停 88 发采集，等主会话裁决**。脚本 `collect_factor_vectors.py --selftest` 已就绪并跑过。
> 未烧预算（仅自检 3 发 + 诊断 3 发 ≈ 6 发），无 checkpoint 污染。

## 一、裁决包硬要求 vs 实测

裁决包 W5 要求：重跑 corr 必须与 `t2v3_blindscreen.json` 旧值**逐位一致（容差 1e-6）**。
上线自检（IFN-gamma，口径逐字复刻 `t2v3_blind.py:164-180`）实测：

| 来源 | corr_TOT_BPAR | corr_TOT_STA | n_shared | GBP1 delta |
|---|---|---|---|---|
| 旧盲筛存档（`t2v3_blindscreen.json`, 12-10） | 0.254 | 0.137 | 104 | — |
| 12-10 full 存档（`IFNG_full.json`）重算 | **0.254** ✅ | **0.137** ✅ | 104 | 0.61329 |
| 今日新 predict（light, key2/UA=t2v3/0.1） | 0.316 ❌ | 0.112 ❌ | 104 | 0.43159 |
| 今日新 predict（light, key3） | 0.316 ❌ | 0.112 ❌ | 104 | 0.43159 |
| 今日新 predict（full/json） | 0.316 ❌ | 0.112 ❌ | 104 | 0.43159 |

自检判据 `round(3)==旧值`：**FAIL**（0.316 vs 0.254）。

## 二、排查结论：不是参数/key/UA 问题，是后端向量漂移

1. 逐字复刻原脚本 payload（hours=24, reference_mode=paired_control, time_steps=1,
   sampling_steps=0, top_k=1324, return_full_panel=false, response_format=json,
   compact_wire=true, preset_name=pbmc, User-Agent=t2v3/0.1）——仍得 0.316。
2. key2 与 key3 结果完全相同（GBP1 均 0.43159）→ 非 key 差异。
3. full 端点与 light 端点结果相同 → 非端点差异。
4. 新旧向量 1324 基因全共享，其中 **495 个逐字相等**，但主效基因系统性偏移：
   IFIT3 0.588→0.315（−0.273）、RSAD2 0.513→0.289（−0.224）、
   GBP1 0.613→0.432（−0.182）、LAP3 0.282→0.121、WARS1 0.337→0.221、
   CXCL10 0.236→0.125、IFIT1 0.178→0.070。
5. 12-10 存档 full 向量能精确复现旧 corr（0.254/0.137）→ 证明旧盲筛确实基于
   当时后端向量；今日同一调用拿到的是**新后端**结果。

**结论**：OrbitCell predict 后端在 12-10 → 12-11 之间发生了模型/权重/采样更新，
同一输入的响应向量改变。这是"确定性"的边界——同一时刻 repeat 完全确定
（max_diff=0.0），但**跨天/跨版本不确定**。

## 三、对裁决包四条硬要求的影响

| 硬要求 | 当前可行性 |
|---|---|
| ① 逐因子 checkpoint 落盘 | ✅ 脚本已实现，随时可跑 |
| ② 重算 corr 与旧值逐位一致（1e-6） | ❌ **不可满足**（后端漂移，实测 0.316≠0.254）；按纪律"不一致因子单独列出不混入" → 88 因子将全部不一致 |
| ③ v4 轴 8×88 矩阵带 n | ✅ 轴向量已确认可构建（GPL570 annot 今日已下载） |
| ④ IFNG_full 复算自检作上线验证 | ⚠️ 存档复算 PASS，但新 predict 自检 FAIL——自检应明确用存档还是新调用 |

## 四、请主会话裁决（三选一或指示）

- **方案 A**（推荐先确认）：承认后端漂移，W5 改用**今日新向量**建 8×88 矩阵，
  "确定性对拍"从"vs 旧值 1e-6"改为"新向量 self-repeat 逐位一致"；
  旧盲筛榜首对比另列一张"新旧后端排名漂移表"（更有科学价值：暴露模型版本敏感性）。
- **方案 B**：坚持旧值对拍 → 只能从 12-10 存档恢复，但存档只有 6 个 full，
  其余 82 因子向量永久丢失，**无法完成 88 因子矩阵**（除非 OrbitCell 提供历史快照 API）。
- **方案 C**：先问 OrbitCell 负责人是否有版本固定/历史推理端点，再决定。

我倾向 A：新向量内部完全自洽（可 self-repeat 验证），且"模型版本漂移"本身就是
值得写进报告的发现；旧值 1e-6 对拍的前提（后端不变）已被证伪。
但**定性归主会话**，我暂停在此不硬烧 88 发。

## 五、附：关键证据命令与产物

- 自检脚本：`research_work\collect_factor_vectors.py --selftest`
- 诊断内联脚本输出见本节表格；原始向量当前未落盘（自检 FAIL 分支未写盘）。
- 旧值来源：`C:\cellgemma_runtime\orbitcell_crossval\t2v3_blindscreen.json`
- 存档 full 向量：`...\IFNG_full.json`（GBP1 delta 0.61329）
