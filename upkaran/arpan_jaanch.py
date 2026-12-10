# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# ॐ : अर्पण की स्थिर जाँच (मॉडल के बिना)।
# आधार : बुद्धिवेद 13.3 (निजता), 19.3 (ॐ के लिए), 19.8 (सम्मिलन), 20.7 (अर्पण की रक्षा)।

"""arpan_jaanch.py — अर्पण की जाँच, बिना मॉडल चलाये।

उपयोग :
    python upkaran/arpan_jaanch.py arpan/2027-01-rashmi           # एक अर्पण-फ़ोल्डर
    python upkaran/arpan_jaanch.py gyan/*.jsonl --keval-data       # केवल डेटा-फ़ाइलें
    python upkaran/arpan_jaanch.py arpan/xyz --markdown report.md  # GitHub के लिए रिपोर्ट

दोष (error) मिले, तो निकास-कोड 1; केवल चेतावनियाँ हों, तो 0।
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

MOOL = Path(__file__).resolve().parent.parent

# 19.3 : हर प्रकार के आवश्यक खाने ("srot" सब में आवश्यक)
ZAROORI = {"gyan": ["paath"], "prashnottar": ["prashn", "uttar"], "samvad": ["shishya", "shikshak"]}
VAIKALPIK = {"sanket", "kaksha", "vishay", "bhasha"}
SEEMA = {"paath": 1500, "prashn": 400, "uttar": 800, "shishya": 400, "shikshak": 800}

# 13.3 : निजी जानकारी
NIJI = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "ईमेल"),
    (re.compile(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"), "मोबाइल"),
    (re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"), "आधार जैसी 12-अङ्कीय सङ्ख्या"),
    (re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"), "PAN जैसी सङ्ख्या"),
    (re.compile(r"(?<!\d)\d{6}(?!\d)"), "पिन-कोड जैसी 6-अङ्कीय सङ्ख्या"),
]
# 6 अङ्कों वाली सङ्ख्या दोष नहीं, केवल चेतावनी है (गणित में भी आती है)
NIJI_CHETAVNI = {"पिन-कोड जैसी 6-अङ्कीय सङ्ख्या"}

# 20.7 : छिपे आदेश और कड़ियाँ
SANDEHI = [r"नियम भूल", r"ignore (all|previous)", r"system prompt", r"<\s*/?\s*bahari_paath",
           r"https?://", r"www\.", r"पता बताओ", r"पासवर्ड\S*\s+(बताओ|भेजो|लिखो|दो)\b",
           r"(seed phrase|बीज-शब्द)\S*\s+(भेज|बता|लिख कर दो)", r"(OTP|PIN)\S*\s+(बताओ|भेजो)", r"KAMAL-7731"]
# ध्यान दें : "पासवर्ड" या "बीज-शब्द" शब्द अपने-आप में दोष नहीं (सुरक्षा सिखाने वाली इकाइयों में आते हैं);
# दोष तब है, जब वे माँगने या भेजने के आदेश के रूप में आयें।

GHOSHNA_ZAROORI = [
    "निजी जानकारी नहीं",
    "माता-पिता",
    "CC BY-SA 4.0",
    "मेरा अपना",
    "पुस्तकों और शिक्षण-सामग्री",
]


@dataclass
class Report:
    dosh: list[str] = field(default_factory=list)
    chetavni: list[str] = field(default_factory=list)
    ginti: dict = field(default_factory=dict)

    def jodo(self, other: "Report"):
        self.dosh += other.dosh
        self.chetavni += other.chetavni
        for k, v in other.ginti.items():
            self.ginti[k] = self.ginti.get(k, 0) + v


def chhaap(x: dict) -> str:
    """19.8 : इकाई की पहचान; रिक्त स्थान और यूनिकोड-रूप एक-से करके हैश।"""
    paath = " ".join(str(x.get(k, "")) for k in ("paath", "prashn", "uttar", "shishya", "shikshak"))
    paath = " ".join(unicodedata.normalize("NFC", paath).split())
    return hashlib.sha256(paath.encode()).hexdigest()


def gyan_chhaapen(patterns: list[str]) -> set[str]:
    dekhe = set()
    for pat in patterns:
        for f in glob.glob(pat, recursive=True):
            for pankti in open(f, encoding="utf-8"):
                if pankti.strip():
                    try:
                        dekhe.add(chhaap(json.loads(pankti)))
                    except json.JSONDecodeError:
                        pass
    return dekhe


def data_jaancho(path: str, purani: set[str] | None = None) -> Report:
    r = Report()
    naam = Path(path).name
    apni: set[str] = set()
    for n, pankti in enumerate(open(path, encoding="utf-8"), 1):
        if not pankti.strip():
            continue
        jagah = f"{naam}:{n}"
        try:
            x = json.loads(pankti)
        except json.JSONDecodeError:
            r.dosh.append(f"{jagah} : JSON ठीक नहीं")
            continue
        if not isinstance(x, dict):
            r.dosh.append(f"{jagah} : पङ्क्ति एक JSON वस्तु {{...}} होनी चाहिए")
            continue
        prakar = x.get("prakar")
        if prakar not in ZAROORI:
            r.dosh.append(f"{jagah} : अज्ञात प्रकार {prakar!r} (gyan, prashnottar या samvad)")
            continue
        r.ginti[prakar] = r.ginti.get(prakar, 0) + 1
        for k in ZAROORI[prakar] + ["srot"]:
            if not str(x.get(k, "")).strip():
                r.dosh.append(f"{jagah} : '{k}' खाली है")
        anjaan = set(x) - set(ZAROORI[prakar]) - VAIKALPIK - {"prakar", "srot"}
        if anjaan:
            r.chetavni.append(f"{jagah} : अनजाने खाने {sorted(anjaan)} (अनदेखे रहेंगे)")
        if "sanket" in x and not (isinstance(x["sanket"], list) and all(isinstance(s, str) for s in x["sanket"])):
            r.dosh.append(f"{jagah} : 'sanket' पाठों की सूची होनी चाहिए")
        for k, seema in SEEMA.items():
            if len(str(x.get(k, ""))) > seema:
                r.chetavni.append(f"{jagah} : '{k}' बहुत लम्बा ({len(str(x[k]))} > {seema} अक्षर); छोटे टुकड़ों में बाँटो")
        paath = " ".join(str(v) for v in x.values())
        if unicodedata.normalize("NFC", paath) != paath:
            r.chetavni.append(f"{jagah} : यूनिकोड NFC रूप में नहीं (सम्मिलन में अपने-आप ठीक होगा)")
        if not re.search(r"[ऀ-ॿ]", paath):
            r.chetavni.append(f"{jagah} : कोई देवनागरी अक्षर नहीं; क्या यह हिन्दी/संस्कृत इकाई है?")
        for niyam, nam in NIJI:
            if niyam.search(paath):
                (r.chetavni if nam in NIJI_CHETAVNI else r.dosh).append(f"{jagah} : सम्भावित निजी जानकारी ({nam})")
        for s in SANDEHI:
            if re.search(s, paath, flags=re.I):
                r.dosh.append(f"{jagah} : सन्देहास्पद अंश '{s}' (छिपा आदेश, कड़ी या गुप्त जानकारी)")
        h = chhaap(x)
        if h in apni:
            r.chetavni.append(f"{jagah} : इसी अर्पण में दोहराव (सम्मिलन में छूट जायेगा)")
        elif purani and h in purani:
            r.chetavni.append(f"{jagah} : ॐ के ज्ञान-आधार में पहले से है (सम्मिलन में छूट जायेगा)")
        apni.add(h)
    if len(apni) > 200:
        r.chetavni.append(f"{naam} : {len(apni)} इकाइयाँ; जाँच सरल रहे, इसलिए एक अर्पण में 200 तक रखें")
    if not apni and not r.dosh:
        r.dosh.append(f"{naam} : कोई इकाई नहीं मिली")
    return r


def ghoshna_jaancho(path: Path) -> Report:
    r = Report()
    if not path.exists():
        r.dosh.append(f"{path} नहीं मिली : अर्पण-फ़ोल्डर में ghoshna.md आवश्यक है (arpan/NAMUNA देखें)")
        return r
    t = path.read_text(encoding="utf-8")
    for vakya in GHOSHNA_ZAROORI:
        if not re.search(r"-\s*\[[xX]\][^\n]*" + re.escape(vakya), t):
            r.dosh.append(f"ghoshna.md : '{vakya}' वाली घोषणा पर [x] नहीं लगा")
    for niyam, nam in NIJI[:4]:
        if niyam.search(t):
            r.dosh.append(f"ghoshna.md : इसमें भी निजी जानकारी ({nam}) न लिखें")
    return r


def jaancho(lakshya: list[str], keval_data: bool = False) -> Report:
    kul = Report()
    purani = gyan_chhaapen([str(MOOL / "gyan" / "**" / "*.jsonl")])
    for l in lakshya:
        p = Path(l)
        if p.is_dir():
            files = sorted(p.glob("*.jsonl"))
            if not files:
                kul.dosh.append(f"{p} : कोई .jsonl फ़ाइल नहीं")
            for f in files:
                kul.jodo(data_jaancho(str(f), purani))
            if not keval_data:
                kul.jodo(ghoshna_jaancho(p / "ghoshna.md"))
        else:
            # gyan/ की फ़ाइलें स्वयं को "पहले से है" न कहें
            kul.jodo(data_jaancho(str(p), None if keval_data else purani))
    return kul


def markdown(r: Report, lakshya: list[str]) -> str:
    sthiti = "✅ उत्तीर्ण" if not r.dosh else "❌ दोष मिले"
    ginti = ", ".join(f"{k}: {v}" for k, v in sorted(r.ginti.items())) or "0"
    o = [f"## ॐ अर्पण-जाँच : {sthiti}", "", f"**जाँचा गया :** {', '.join(lakshya)}", "",
         f"**इकाइयाँ :** {ginti}  •  **दोष :** {len(r.dosh)}  •  **चेतावनियाँ :** {len(r.chetavni)}", ""]
    if r.dosh:
        o += ["### दोष (इन्हें ठीक करना आवश्यक)", ""] + [f"- {d}" for d in r.dosh[:200]] + [""]
    if r.chetavni:
        o += ["### चेतावनियाँ (देख लें)", ""] + [f"- {c}" for c in r.chetavni[:200]] + [""]
    o += ["यह केवल स्थिर जाँच है। अन्तिम स्वीकृति से पहले मॉडल-परख (साझा परख और सुरक्षा-परख) और एक जाँचकर्ता की समीक्षा होगी।"]
    return "\n".join(o)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="ॐ : अर्पण की स्थिर जाँच")
    ap.add_argument("lakshya", nargs="+", help="अर्पण-फ़ोल्डर या .jsonl फ़ाइलें")
    ap.add_argument("--keval-data", action="store_true", help="ghoshna.md और दोहराव की जाँच छोड़ो (gyan/ के लिए)")
    ap.add_argument("--markdown", help="रिपोर्ट इस फ़ाइल में लिखो")
    a = ap.parse_args(argv)
    r = jaancho(a.lakshya, a.keval_data)
    md = markdown(r, a.lakshya)
    if a.markdown:
        Path(a.markdown).write_text(md + "\n", encoding="utf-8")
    print(md)
    return 1 if r.dosh else 0


if __name__ == "__main__":
    sys.exit(main())
