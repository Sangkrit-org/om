# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# ॐ : "ॐ सांकृतम्" पुस्तकों के स्रोत (Markdown) से बीज ज्ञान-आधार बनाना।

"""pustak_se_gyan.py — पुस्तक के अभ्यास-प्रश्न+उत्तर और शब्दावली से ॐ की इकाइयाँ।

    python upkaran/pustak_se_gyan.py --pustak मुद्रावेद \\
        --adhyay "mv/ch/ch[0-9]*.md" --uttar mv/ans --shabdavali mv/ch/shabd.md \\
        --out gyan/pustak/mudraved.jsonl

अपेक्षित रूप : हर अध्याय-फ़ाइल "# अध्याय N : शीर्षक" से आरम्भ हो और उसमें "## अभ्यास" के नीचे
"1. प्रश्न" वाली सूची हो; उत्तर-फ़ाइल ans/NN.md में उसी क्रम से "1. उत्तर"।
शब्दावली : Markdown तालिका | शब्द | अंग्रेज़ी | सरल अर्थ | अध्याय |।

वे प्रश्न छोड़ दिये जाते हैं, जिनका उत्तर व्यक्तिगत है ("स्वयं"), या जिनमें प्रोग्राम चलाना है।
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import unicodedata
from pathlib import Path

CHHODO_PRASHN = [r"`", r"प्रोग्राम", r"Python से", r"अपनी कॉपी", r"अपने परिवार", r"तुम्हें कौन-सा",
                 r"तालिका से कोई", r"नीचे का"]
CHHODO_UTTAR = [r"^स्वयं", r"स्वयं का उत्तर", r"स्वयं बनाओ"]


def saaf(t: str) -> str:
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\s+", " ", t).strip()
    return unicodedata.normalize("NFC", t)


def suchi(t: str) -> dict[int, str]:
    """'1. ...' वाली सूची : क्रमाङ्क -> पाठ (कई पङ्क्तियों वाले बिन्दु जोड़ कर)।"""
    out, n = {}, None
    for line in t.splitlines():
        m = re.match(r"^(\d+)\.\s+(.*)", line)
        if m:
            n = int(m.group(1))
            out[n] = m.group(2)
        elif n is not None and line.strip() and not line.startswith("#"):
            out[n] += " " + line.strip()
        elif line.startswith("#"):
            n = None
    return {k: saaf(v) for k, v in out.items()}


def prashnottar(pustak: str, adhyay_glob: str, uttar_dir: str) -> list[dict]:
    out = []
    for f in sorted(glob.glob(adhyay_glob)):
        t = Path(f).read_text(encoding="utf-8")
        m = re.match(r"#\s*अध्याय\s+(\d+)", t)
        if not m or "## अभ्यास" not in t:
            continue
        n = int(m.group(1))
        uf = Path(uttar_dir) / f"{n:02d}.md"
        if not uf.exists():
            continue
        prashn = suchi(t.split("## अभ्यास", 1)[1])
        uttar = suchi(uf.read_text(encoding="utf-8"))
        for k, p in prashn.items():
            u = uttar.get(k)
            if not u or any(re.search(s, p) for s in CHHODO_PRASHN) or any(re.search(s, u) for s in CHHODO_UTTAR):
                continue
            out.append({"prakar": "prashnottar", "srot": f"{pustak}/अध्याय {n}/प्रश्न {k}",
                        "prashn": p, "uttar": u})
    return out


def shabdavali(pustak: str, file: str) -> list[dict]:
    out = []
    for line in Path(file).read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 3 or c[0] in ("शब्द", "") or set(c[0]) <= set("-: "):
            continue
        shabd, angrezi, arth = c[0], c[1].strip("()"), c[2]
        adhyay = f" (अध्याय {c[3]})" if len(c) > 3 and c[3] else ""
        paath = f"{shabd} (अंग्रेज़ी : {angrezi}) : {arth}।" if angrezi and angrezi != shabd else f"{shabd} : {arth}।"
        out.append({"prakar": "gyan", "srot": f"{pustak}/शब्दावली{adhyay}", "paath": saaf(paath)})
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pustak", required=True)
    ap.add_argument("--adhyay")
    ap.add_argument("--uttar")
    ap.add_argument("--shabdavali")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    ikaiyan = []
    if a.shabdavali:
        ikaiyan += shabdavali(a.pustak, a.shabdavali)
    if a.adhyay and a.uttar:
        ikaiyan += prashnottar(a.pustak, a.adhyay, a.uttar)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as o:
        for x in ikaiyan:
            o.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(f"{a.out} : {len(ikaiyan)} इकाइयाँ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
