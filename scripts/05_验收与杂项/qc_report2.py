# -*- coding: utf-8 -*-
"""报告质检: 页数/文本抽样/关键数字在位。"""
import sys

sys.path.insert(0, (r"C:\Users\<localuser>\.zcode\cli\plugins\cache\zcode-plugins-official"
                    r"\pdf\0.2.11\skills\pdf\scripts"))
from pypdf import PdfReader

P = r"D:\zai workplace 1\虚拟细胞耐受筛选研究报告.pdf"
r = PdfReader(P)
n = len(r.pages)
print("pages:", n)
allt = "".join((p.extract_text() or "") for p in r.pages)
checks = ["虚拟细胞模型交叉评测", "−0.21", "+0.733", "+0.331",
          "GBP1", "髓系清扫", "B 细胞耐受程序证伪", "IL-27", "DMF",
          "盲测", "GSE224445", "不可临床", "TAME", "MZB1", "IDO1"]
missing = [c for c in checks if c not in allt]
print("关键词缺失:", missing if missing else "无——全部在位")
print("总字符:", len(allt))
first = r.pages[0].extract_text()[:120].replace("\n", " ")
print("首页开头:", first)
