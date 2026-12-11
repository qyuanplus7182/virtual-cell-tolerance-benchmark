# 研究脚本归档 — 虚拟细胞模型交叉评测与移植耐受筛选

研究执行顺序: 04(模型接口与key管理) → 01(真值打分) → 03(逆推与靶态)
→ 02(盲测管线) → 05(验收与报告)。

## ⚠ 发布前必做
- 02/03/04 目录多个脚本**硬编码 API key**,发布到 GitHub 前必须改为
  环境变量并逐文件扫描(发布门槛)。
- 原始数据集不随仓库分发,使用各脚本头部注释中的 GEO / 仓库链接。

## 数据源速查
- Parse 字典真值: theislab/HumanCytokineDict (mini CSV, 87种/原始90种)
- GSE217762 (Azim 2023, 耐受靶态) / GSE224445 (Bae 2023, 盲测)
- 盲筛结果: C:\cellgemma_runtime\orbitcell_crossval\t2v3_blindscreen.json
