# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# ॐ : "ॐ सांकृतम्" की Kindle (.docx) पुस्तकों से ज्ञान-इकाइयाँ बनाना।

"""docx_se_gyan.py — पुस्तक की docx से ॐ की शिक्षण-इकाइयाँ (केवल सार, शब्दावली, श्लोक; पूरा पाठ कभी नहीं)।

    python upkaran/docx_se_gyan.py --pustak वंशवेद वंशवेद-Kindle.docx --out gyan/niji/vanshved.jsonl

क्या निकलता है :
  * "सार", "परिचय", "कथा-सूत्र" और "आज का काम" वाली पट्टिकाएँ, और "अध्याय-सार" शीर्षक के नीचे की सूची;
  * शब्दावली की तालिकाएँ (पहला खाना "शब्द" या जिनमें "अर्थ" का खाना हो), हर पङ्क्ति एक इकाई;
  * श्लोक (॥ n ॥ वाले अनुच्छेद) और उनके ठीक बाद का भावार्थ;
  * भूमिका का संचालक सूत्र ("… का संचालक सूत्र है, …") और उसके ठीक बाद की सूत्र-पट्टिका;
  * "इस पुस्तक के बारे में" के अनुच्छेद;
  * --aarambh देने पर हर अध्याय (Heading 2) का पहला अनुच्छेद (जिन पुस्तकों में सार-पट्टिका नहीं)।

अध्याय का नाम हर अध्याय के अन्त की "ॐ के लिए • अध्याय N : शीर्षक" पट्टिका से लिया जाता है।

महत्त्वपूर्ण : पुस्तकों से बनी इकाइयाँ © राजेन्द्र कुमार पाण्डेय, सर्वाधिकार सुरक्षित हैं। उन्हें gyan/niji/ में
रखें; वह फ़ोल्डर .gitignore में है और कभी सार्वजनिक भण्डार में नहीं जाता (निर्णय-पञ्जी N0007)।
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path

PATTIKA = ("सार", "परिचय", "कथा-सूत्र", "आज का काम")
SHABD_SHIRSHAK = ("शब्द", "पारिभाषिक शब्द", "सामग्री")
SEEMA = 1450
SHLOK = re.compile(r"॥\s*[०-९0-9]+\s*॥")
OM_PATTIKA = re.compile(r"^ॐ के लिए\s*•\s*(.+)$")


def saaf(t: str) -> str:
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    t = re.sub(r"\s*\n\s*", " ", t).strip()
    return unicodedata.normalize("NFC", t)


def chhota(t: str, seema: int = SEEMA) -> str:
    if len(t) <= seema:
        return t
    kat = t[:seema]
    i = max(kat.rfind("।"), kat.rfind(". "), kat.rfind(";"))
    return (kat[: i + 1] if i > seema // 2 else kat).strip()


def ikaiyan(docx_path: str, pustak: str, aarambh: bool = False, bina_shabdavali: bool = False) -> list[dict]:
    import docx  # python-docx
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    d = docx.Document(docx_path)
    out: list[dict] = []
    lambit: list[dict] = []          # अध्याय का नाम मिलने तक रुकी इकाइयाँ
    shirshak = ""                    # अन्तिम शीर्षक
    sar_sangrah: list[str] | None = None
    aarambh_chahiye = False
    pichla_shlok: dict | None = None
    sutra_patti = ""                 # संचालक सूत्र का नाम, उसके बाद की पट्टिका पहचानने के लिए
    parichay = 0                     # "इस पुस्तक के बारे में" के नीचे बचे अनुच्छेद
    pichla_para = ""                 # श्लोक के पहले आधे भाग के लिए

    def jodo(prakar_naam: str, paath: str):
        paath = chhota(saaf(paath))
        if len(paath) < 12:
            return
        lambit.append({"prakar": "gyan", "_bhag": prakar_naam, "_shirshak": shirshak, "paath": paath})

    def sar_band():
        nonlocal sar_sangrah
        if sar_sangrah:
            jodo("अध्याय-सार", "अध्याय-सार : " + " ".join(s.rstrip("।") + "।" for s in sar_sangrah))
        sar_sangrah = None

    pattikayen = [0]

    def adhyay_mila(naam: str):
        pattikayen[0] += 1
        for x in lambit:
            x["_adhyay"] = naam
            out.append(x)
        lambit.clear()

    for el in d.element.body.iterchildren():
        if el.tag.endswith("}p"):
            p = Paragraph(el, d)
            t = p.text.strip()
            shaili = p.style.name if p.style is not None else ""
            if shaili.startswith("Heading") or shaili == "Title":
                sar_band()
                shirshak = t
                if t == "अध्याय-सार":
                    sar_sangrah = []
                aarambh_chahiye = aarambh and shaili == "Heading 2"
                pichla_shlok = None
                parichay = 3 if t == "इस पुस्तक के बारे में" else 0
                sutra_patti = ""
                continue
            if not t:
                continue
            pichla_para, t_pichla = t, pichla_para
            if t == "इस पुस्तक के बारे में":
                parichay = 3
                continue
            if "का संचालक सूत्र है" in t and len(t) < 200:
                jodo("संचालक सूत्र", t)
                sutra_patti = t.split("का संचालक सूत्र है", 1)[1].strip(" ,।")[:8]
                continue
            if parichay:
                jodo("पुस्तक-परिचय", t)
                parichay -= 1
                continue
            if sar_sangrah is not None:
                sar_sangrah.append(t)
                continue
            if aarambh_chahiye:
                jodo("आरम्भ", f"{shirshak} : {t}")
                aarambh_chahiye = False
            if SHLOK.search(t):
                ardh = t_pichla if (t_pichla and len(t_pichla) < 120 and t_pichla.rstrip().endswith(("।", "|"))
                                    and not SHLOK.search(t_pichla)) else ""
                pichla_shlok = {"paath": (ardh + " " + t).strip()}
                continue
            if pichla_shlok is not None:
                jodo("श्लोक", f"{pichla_shlok['paath']} — भावार्थ : {t}")
                pichla_shlok = None
        elif el.tag.endswith("}tbl"):
            sar_band()
            pichla_shlok = None
            tb = Table(el, d)
            try:
                rows = [[c.text.strip() for c in r.cells] for r in tb.rows]
            except Exception:
                continue
            if not rows or not rows[0]:
                continue
            if sutra_patti:
                paath = " ".join(dict.fromkeys(c for r in rows for c in r if c))
                naam, sutra_patti = sutra_patti, ""
                if naam in paath:
                    jodo("संचालक सूत्र", paath)
                    continue
            pehla = rows[0][0]
            m = OM_PATTIKA.match(pehla.split("\n", 1)[0].strip())
            if m:
                adhyay_mila(saaf(m.group(1)))
                continue
            if len(rows) == 1 and len(set(rows[0])) == 1:
                lebal, _, shesh = pehla.partition("\n")
                lebal = lebal.strip()
                if lebal in PATTIKA and shesh.strip():
                    jodo(lebal, f"{lebal} : {shesh}")
                continue
            sh = [c.strip() for c in rows[0]]
            if bina_shabdavali or len(rows) < 2 or len(sh) < 2:
                continue
            if sh[0] in SHABD_SHIRSHAK or any("अर्थ" in c for c in sh[1:]):
                for r in rows[1:]:
                    c = [x for i, x in enumerate(r) if i == 0 or x != r[i - 1]]
                    if len(c) < 2 or not c[0] or not any(c[1:]):
                        continue
                    jodo("शब्दावली", f"{c[0]} : " + " ; ".join(x for x in c[1:] if x))
    sar_band()
    out.extend(lambit)                        # अन्तिम "ॐ के लिए" के बाद का भाग (परिशिष्ट, शब्दकोश)
    # अध्याय-नाम "ॐ के लिए" पट्टिकाओं से, यदि पुस्तक में वे हर अध्याय में हों; नहीं तो अपने शीर्षक से
    for x in out:
        naam = x.pop("_adhyay", None) if pattikayen[0] >= 5 else None
        shir = x.pop("_shirshak")
        x.pop("_adhyay", None)
        x["srot"] = f"{pustak}/{naam or shir or 'परिशिष्ट'}/{x.pop('_bhag')}".replace("\n", " ")
    dekhe, antim = set(), []
    for x in out:
        if x["paath"] not in dekhe:
            dekhe.add(x["paath"])
            antim.append({"prakar": "gyan", "srot": x["srot"], "paath": x["paath"]})
    return antim


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("--pustak", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--aarambh", action="store_true", help="हर Heading 2 अध्याय का पहला अनुच्छेद भी")
    ap.add_argument("--bina-shabdavali", action="store_true", help="शब्दावली छोड़ें (जो पहले से ज्ञान-आधार में है)")
    a = ap.parse_args(argv)
    x = ikaiyan(a.docx, a.pustak, a.aarambh, a.bina_shabdavali)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as o:
        for i in x:
            o.write(json.dumps(i, ensure_ascii=False) + "\n")
    print(f"{a.out} : {len(x)} इकाइयाँ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
