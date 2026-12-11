# -*- coding: utf-8 -*-
"""速览 human_cytokine_dict_mini.csv 结构: 列名/ cytokine命名/ 细胞类型/ 行数。"""
import csv
import itertools

P = r"C:\cellgemma_runtime\parse_truth\human_cytokine_dict_mini.csv"
f = open(P, encoding="utf-8", errors="replace")
rdr = csv.reader(f)
head = next(rdr)
print("columns:", head)
rows = list(itertools.islice(rdr, 5))
for r in rows:
    print(r[:8], "..." if len(r) > 8 else "")
