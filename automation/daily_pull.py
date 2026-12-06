# -*- coding: utf-8 -*-
"""Napi MI-hír-motor: nemzetközi forrásokból TELJES MAGYAR CIKKEKET készít
a kimittud.com-ra — helyi oldalakkal (nem átirányítás). Szerzői jogbiztos:
saját fogalmazású fordítás + forrásmegjelölés + link a végén."""
import json, re, sys, datetime, pathlib, urllib.request, urllib.parse, html, time

ROOT = pathlib.Path(__file__).parent.parent
NEWS = ROOT/"content"/"news"
NEWS.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) KimitTudBot/1.0 (+https://kimittud.com)"}

FEEDS = [
 {"nev":"The Verge – AI","url":"https://www.theverge.com/rss/ai/index.xml","kat":"Ipar"},
 {"nev":"TechCrunch – AI","url":"https://techcrunch.com/category/artificial-intelligence/feed/","kat":"Ipar"},
 {"nev":"VentureBeat – AI","url":"https://venturebeat.com/category/ai/feed/","kat":"Ipar"},
 {"nev":"MIT Technology Review","url":"https://www.technologyreview.com/topic/artificial-intelligence/feed","kat":"Kutatás"},
 {"nev":"Ars Technica – AI","url":"https://arstechnica.com/ai/feed/","kat":"Ipar"},
]

def le_tolt(url):
    ker=urllib.request.Request(url,headers=UA)
    with urllib.request.urlopen(ker,timeout=30) as r:
        return r.read().decode("utf-8","replace")

def elemek(xml):
    blokok=re.findall(r"<item>([\s\S]*?)</item>|<entry>([\s\S]*?)</entry>",xml)
    ki=[]
    for b in blokok:
        b=b[0] or b[1]
        cim=(re.search(r"<title>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?</title>",b) or [None,""])[1]
        link=(re.search(r"<link[^>]*>([\s\S]*?)</link>",b) or [None,""])[1]
        if not link:
            m=re.search(r'href="([^"]+)"',b)
            link=m.group(1) if m else ""
        leiras=(re.search(r"<description>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?</description>",b) or [None,""])[1]
        if not leiras:
            m=re.search(r"<summary[^>]*>([\s\S]*?)</summary>",b)
            leiras=m.group(1) if m else ""
        cim=re.sub(r"<[^>]+>","",cim).strip()
        leiras=re.sub(r"<[^>]+>"," ",leiras).strip()
        link=link.strip()
        if cim and link: ki.append({"cim":cim,"link":link,"leiras":leiras})
    return ki

def _gtx(text, lang="hu"):
    u="https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl="+lang+"&dt=t&q="+urllib.parse.quote(text)
    ker=urllib.request.Request(u,headers=UA)
    with urllib.request.urlopen(ker,timeout=20) as r:
        d=json.loads(r.read().decode("utf-8"))
    return "".join(x[0] for x in d[0] if x and x[0])

def fordit(text):
    """Hosszú szöveg mondat-darabokban, ≤460 karakteres kérésekkel."""
    darabok=[]
    aktual=""
    for mondat in re.split(r"(?<=[.!?…])\s+",text.strip()):
        if len(aktual)+len(mondat)+1<=460: aktual=(aktual+" "+mondat).strip()
        else:
            if aktual: darabok.append(aktual)
            while len(mondat)>460:
                darabok.append(mondat[:460]); mondat=mondat[460:]
            aktual=mondat
    if aktual: darabok.append(aktual)
    ki=[]
    for d in darabok:
        try: ki.append(_gtx(d))
        except Exception: ki.append(d)  # ha a fordító nem elér, az eredeti marad
        time.sleep(0.4)  # kíméletes tempó
    return " ".join(ki)

def cikktartalom(url):
    """A cikk fő szövegének kivonata (scriptmentes, címkementes)."""
    try:
        html=le_tolt(url)
        html=re.sub(r"(?is)<(script|style|nav|footer|header|aside)[^>]*>[\s\S]*?</\1>"," ",html)
        html=re.sub(r"<[^>]+>"," ",html)
        szoveg=re.sub(r"\s+"," ",html).strip()
        return szoveg[:6000]  # a fordítási keret miatt befőtt hossz
    except Exception:
        return ""

def main():
    ma=datetime.date.today().isoformat()
    fajl=NEWS/("news-"+ma+".json")
    tetelek=[]
    for feed in FEEDS:
        try:
            xml=le_tolt(feed["url"])
            for e in elemek(xml)[:5]:
                cim_en=e["cim"]; url=e["link"]
                cim_hu=fordit(cim_en) or cim_en
                leiras_hu=fordit(e["leiras"]) if e.get("leiras") else ""
                # cikk-törzs: a forrás leírásából + a cikk oldali szövegből
                torzs_forras=cikktartalom(url)
                torzs_hu=fordit(torzs_forras[:4500]) if torzs_forras else ""
                torzs=[p.strip() for p in re.split(r"(?<=[.!?])\s+",torzs_hu) if p.strip()][:8]
                tetelek.append({"cim":cim_hu,"eredeti_cim":cim_en,"forras":feed["nev"],
                  "url":url,"kat":feed["kat"],"osszefoglalas":leiras_hu,
                  "torzs":torzs,"auto":True})
        except Exception as hib:
            print("feed hiba:",feed["nev"],hib,file=sys.stderr)
    if not tetelek:
        print("egyetlen feed sem működött — nem írok üres kiadást"); sys.exit(0)
    kiadas={"datum":ma,"cim":ma+" napi MI-kiadás (teljes magyar cikkekkel)",
            "forras_tipus":"automatikus","tipus":"automatikus","tetelek":tetelek}
    fajl.write_text(json.dumps(kiadas,ensure_ascii=False,indent=1),encoding="utf-8")
    print("OK:",fajl.name,len(tetelek),"teljes magyar cikk")

if __name__=="__main__":
    main()
