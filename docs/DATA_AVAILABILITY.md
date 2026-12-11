# 数据与代码可用性（DATA AVAILABILITY · 草稿 v1）

> 撰写：Hy（副 agent）· 2026-12-11 · 供主会话验收后入 GitHub 包
> 原则：**只链接原始来源，不转传数据**。所有直链 2026-12-11 用 HEAD 核验。
> 下载器：`D:\zai workspace 1\research_work\download_data.py`（已登记 CHANGES）。

## 一、数据来源总表

所有 GEO 数据经 NCBI FTP over HTTPS（`https://ftp.ncbi.nlm.nih.gov/geo/...`）。
分桶规则实测：GSE 号去尾 3 位 + `nnn`（如 GSE173879 → `GSE173nnn`）；
GPL 号 <1000 → `GPLnnn`（GPL570 → `GPLnnn/GPL570`），GPL8798 → `GPL8nnn`。

| ID | 原始直链 | 大小(B) | 本地已存 | MD5 | 用途 |
|---|---|---|---|---|---|
| GSE173879_RAW | `.../geo/series/GSE173nnn/GSE173879/suppl/GSE173879_RAW.tar` | 218,112,000 | ✅ | `ac7d5c08086dc2942e6634104422de0d` | senolytic 真值（13 GSM，3 个 nav 臂） |
| GSE276742_h5ad | `.../geo/series/GSE276nnn/GSE276742/suppl/GSE276742_final_total.h5ad` | 5,387,235,866 | ✅ | 未算(5GB) | E2 分解（88,940 细胞×21,799 基因） |
| GSE276742_RAW | `.../geo/series/GSE276nnn/GSE276742/suppl/GSE276742_RAW.tar` | 3,604,480 | ✅ | 未算 | 小补包（实测为 TCR/BCR contig，无标签） |
| GSE22229_matrix | `.../geo/series/GSE22nnn/GSE22229/matrix/GSE22229_series_matrix.txt.gz` | 17,440,014 | ✅(C盘副本) | 未算 | TOL-SI / HV-SI 轴 |
| GSE28842_matrix | `.../geo/series/GSE28nnn/GSE28842/matrix/GSE28842_series_matrix.txt.gz` | 15,718,359 | ✅(C盘副本) | 未算 | TOL-NonTOL 轴 |
| GSE47755_matrix | `.../geo/series/GSE47nnn/GSE47755/matrix/GSE47755_series_matrix.txt.gz` | 61,852,669 | ✅(C盘副本) | 未算 | TOL-STA/TOL-CR/STA-CR 轴（GPL8798） |
| GSE224445_RAW | `.../geo/series/GSE224nnn/GSE224445/suppl/GSE224445_RAW.tar` | 5,765,120 | ✅ | 未算 | Bae2023 耐受盲测 4 bead |
| GSE224445_matrix | `.../geo/series/GSE224nnn/GSE224445/matrix/GSE224445_series_matrix.txt.gz` | 3,113 | ✅ | 未算 | metadata only |
| GPL8798_SOFT | `.../geo/platforms/GPL8nnn/GPL8798/soft/GPL8798_family.soft.gz` | 95,093,851 | ✅ | 未算 | GSE47755 probe→GENE_SYMBOL 映射 |
| GPL570_annot | `.../geo/platforms/GPLnnn/GPL570/annot/GPL570.annot.gz` | 8,471,521 | ✅(2026-12-11下载) | 未算 | GSE22229/GSE28842 probe→gene |
| Parse mini CSV | `https://raw.githubusercontent.com/theislab/HumanCytokineDict/main/data/human_cytokine_dict.csv` | 未核(本地 77,932,332) | ✅(C盘) | `b7ded8753dee2134ffaed2655fe4d70b` | T1 真值字典（87 种） |
| GSE224445_BD_panel | 非 GEO 标准 suppl（BD 面板 fasta 由包内提供） | 46,278 | ✅ | `f4a37065eab4598c3ecc4a1b9c018f28` | 399 基因 panel probe→symbol |

**MD5 说明**：已现算 3 个关键文件（GSE173879 RAW、Parse mini、BD panel）。
其余大文件未预算 MD5（5GB 需分钟级 IO）；`download_data.py --verify` 会在下载后
自动算 MD5 并对有记录的条目校验。无 GEO 官方 MD5 可拉取时，本地计算值仅作
副本一致性校验，不作来源真实性证明。

## 二、已知文件陷阱（写进可用性声明）

1. `GSE276742_final_total_cell.h5ad`（398MB）**内部损坏**：superblock EOF=2.58GB
   与实际 380MB 不符，`h5py` 打不开。**必须用 5.4GB 的 `GSE276742_final_total.h5ad`**
   （superblock 自洽，88,940×21,799）。
2. `GSE276742_RAW.tar`（3.6MB）内部是 TCR/BCR contig 表，无细胞标签，不用于分解。
3. GPL8798 是 **MWG cancerochip**（数字型探针），不是 Affymetrix HuGene-1_1-st；
   符号映射来自平台表 `GENE_SYMBOL`，SOFT 分桶 `GPL8nnn`（非 `GPL87nnn`）。
4. GEO platform 注释文件名 = `{GPL}.annot.gz`，不是 `{GPL}.gz`。
5. 国内环境 GitHub raw 直连可能被重置 → 备用 `codeload.github.com` 整仓 zip 或
   `api.github.com`（`Accept: application/vnd.github.raw`）；curl 加 `--ssl-no-revoke`。

## 三、下载器用法

```bash
PY="C:/Users/<localuser>/AppData/Local/Programs/Python/Python314/python.exe"
"$PY" -I -X utf8 D:/zai\ workspace\ 1/research_work/download_data.py --list
"$PY" -I -X utf8 D:/zai\ workspace\ 1/research_work/download_data.py --group core
"$PY" -I -X utf8 D:/zai\ workspace\ 1/research_work/download_data.py --id GSE276742_h5ad
```

- `--list` 列全部条目（ID/大小/URL/分组）。
- `--group core|heavy` 分组下载；core=10 条（含 5GB 除外的全部），heavy=GSE276742 h5ad。
- `--id` 指定单条；`--all` 全部；大小/MD5 校验默认开启，用 `--no-verify` 关闭。
- 已存在文件默认跳过（只报大小），`--force` 强制重下。
- 下载到 `D:\zai workplace 1\downloads\`，`--dest` 可改。

## 四、代码可用性

- 本研究全部脚本正本：`D:\zai workspace 1\research_work\`（含 `CHANGES.md` 登记簿）。
- 归档层：`D:\zai workplace 1\research_scripts\`（41 脚本分类，README 含执行顺序）。
- 主会话工作层（只读）：`C:\cellgemma_runtime\`（oc_wire_upload.py / oc_trajectory.py /
  key 文件 / 产物 JSON 原档）。**key 明文不随包发布**。
- 依赖：Python ≥3.14（numpy 2.5 / scipy 1.18 / `compression.zstd` 标准库）；
  h5py/anndata（E2 分解）；无 GPU。
- OrbitCell 为闭源云 API，需自行申请学术 key（`https://api.orbitcell.cn/apply`）；
  本研究仅用其预测输出，不发布模型权重。
