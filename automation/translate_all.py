# -*- coding: utf-8 -*-
"""Összes tartalom-kifejezés begyűjtése és EN/DE fordítása (szolgáltató-lánccal, cache)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import i18n
from content_data import MODULES, LESSONS, LEADERS, TOOLS, GLOSSARY, FACTS, SEED_DIGESTS, META
from content_extra import DIAGNOSTIC, QUIZ_BANK, MOTHOD
from content_cikkek import CIKK_TORZSEK

def gyujt(x, ki):
    if isinstance(x,str): ki.append(x)
    elif isinstance(x,list) or isinstance(x,tuple):
        for i in x: gyujt(i,ki)
    elif isinstance(x,dict):
        for v in x.values(): gyujt(v,ki)

forras=[MODULES,LESSONS,LEADERS,TOOLS,FACTS,SEED_DIGESTS,META,
        [k for k,_ in GLOSSARY],[v for _,v in GLOSSARY],DIAGNOSTIC,QUIZ_BANK,MOTHOD,
        [p for t in CIKK_TORZSEK.values() for p in t]]
egyedi=[]
for ds in forras:
    gyujt(ds,egyedi)
egyedi=list(dict.fromkeys([t for t in egyedi if t.strip()]))
print("összes kifejezés:",len(egyedi))
for lang in ("en","de"):
    i18n.fordit_tomeg(egyedi,lang)
    print("kész:",lang)
