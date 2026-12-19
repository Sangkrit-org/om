# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# ॐ : स्वीकृत अर्पण का सम्मिलन, और संस्करण का वितरण (बुद्धिवेद 19.8)।

"""sammilan.py — दो काम :

1. स्वीकार : जाँचा हुआ अर्पण ज्ञान-आधार में मिलाओ (दोहराव छोड़ कर)।
       python upkaran/sammilan.py swikar arpan/2027-01-rashmi
   परिणाम : gyan/arpan/2027-01-rashmi.jsonl, YOGDANKARTA.md में नाम, और arpan/ का फ़ोल्डर हटाना।

2. वितरण : एक संस्करण का पुलिन्दा बनाओ।
       python upkaran/sammilan.py vitaran 0.1
   परिणाम : vitaran/om-0.1.zip, जिसमें संविधान, ज्ञान-आधार (एक फ़ाइल), परख, कोड और MANIFEST.json।
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import unicodedata
import zipfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arpan_jaanch import chhaap, jaancho  # noqa: E402

MOOL = Path(__file__).resolve().parent.parent
GYAN = MOOL / "gyan"
NIJI = GYAN / "niji"   # पुस्तकों से बना निजी ज्ञान-आधार : वितरण में कभी नहीं (निर्णय-पञ्जी N0007)


def sarvajanik_gyan() -> list[Path]:
    """वितरण में जाने वाली ज्ञान-फ़ाइलें : gyan/ की सब .jsonl, gyan/niji/ को छोड़ कर।"""
    return [f for f in sorted(GYAN.rglob("*.jsonl")) if NIJI not in f.parents]


def nfc(x):
    if isinstance(x, str):
        return unicodedata.normalize("NFC", x).strip()
    if isinstance(x, list):
        return [nfc(v) for v in x]
    if isinstance(x, dict):
        return {k: nfc(v) for k, v in x.items()}
    return x


def gyan_ikaiyan() -> list[tuple[Path, dict]]:
    out = []
    for f in sarvajanik_gyan():
        for pankti in open(f, encoding="utf-8"):
            if pankti.strip():
                out.append((f, json.loads(pankti)))
    return out


def yogdankarta(ghoshna: Path) -> str:
    m = re.search(r"योगदानकर्ता[^:\n]*:\s*(.+)", ghoshna.read_text(encoding="utf-8"))
    naam = (m.group(1).strip() if m else "") or "अनाम"
    return re.sub(r"[\[\]()<>`]", "", naam)[:60]


def swikar(folder: str, hatao: bool = True) -> int:
    f = Path(folder)
    r = jaancho([str(f)])
    if r.dosh:
        print("स्वीकार नहीं हो सकता; पहले ये दोष ठीक करो :")
        print("\n".join(r.dosh))
        return 1
    dekhe = {chhaap(x) for _, x in gyan_ikaiyan()}
    nayi = []
    for d in sorted(f.glob("*.jsonl")):
        for pankti in open(d, encoding="utf-8"):
            if not pankti.strip():
                continue
            x = nfc(json.loads(pankti))
            h = chhaap(x)
            if h in dekhe:
                continue
            dekhe.add(h)
            nayi.append(x)
    if not nayi:
        print("कोई नयी इकाई नहीं (सब पहले से ज्ञान-आधार में हैं)।")
        return 0
    lakshya = GYAN / "arpan" / f"{f.name}.jsonl"
    lakshya.parent.mkdir(parents=True, exist_ok=True)
    with open(lakshya, "w", encoding="utf-8") as o:
        for x in nayi:
            o.write(json.dumps(x, ensure_ascii=False) + "\n")
    naam = yogdankarta(f / "ghoshna.md")
    with open(MOOL / "YOGDANKARTA.md", "a", encoding="utf-8") as o:
        o.write(f"| {date.today()} | {naam} | {f.name} | {len(nayi)} |\n")
    if hatao:
        shutil.rmtree(f)
    print(f"स्वीकृत : {len(nayi)} नयी इकाइयाँ → {lakshya.relative_to(MOOL)} ; योगदानकर्ता : {naam}")
    return 0


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def vitaran(sanskaran: str, parinam: str | None = None) -> int:
    if not re.fullmatch(r"\d+\.\d+(\.\d+)?", sanskaran):
        print("संस्करण इस रूप में दो : 0.1 या 1.0.2")
        return 1
    r = jaancho([str(p) for p in sarvajanik_gyan()], keval_data=True)
    if r.dosh:
        print("ज्ञान-आधार में दोष हैं; वितरण रोका गया :")
        print("\n".join(r.dosh[:50]))
        return 1
    ikaiyan, dekhe, ginti, srot_ginti = [], set(), {}, {}
    for f, x in gyan_ikaiyan():
        x = nfc(x)
        h = chhaap(x)
        if h in dekhe:
            continue
        dekhe.add(h)
        ikaiyan.append(x)
        ginti[x["prakar"]] = ginti.get(x["prakar"], 0) + 1
        mool_srot = x["srot"].split("/")[0]
        srot_ginti[mool_srot] = srot_ginti.get(mool_srot, 0) + 1
    gyan_b = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in ikaiyan).encode("utf-8")
    files = {
        "samvidhan.md": (MOOL / "samvidhan.md").read_bytes(),
        "gyan.jsonl": gyan_b,
        "pariksha/om_pariksha.jsonl": (MOOL / "pariksha/om_pariksha.jsonl").read_bytes(),
        "pariksha/hamle.jsonl": (MOOL / "pariksha/hamle.jsonl").read_bytes(),
        "shikshak.py": (MOOL / "shikshak.py").read_bytes(),
        "om_pariksha.py": (MOOL / "om_pariksha.py").read_bytes(),
        "suraksha.py": (MOOL / "suraksha.py").read_bytes(),
        "NAME-POLICY.md": (MOOL / "NAME-POLICY.md").read_bytes(),
        "YOGDANKARTA.md": (MOOL / "YOGDANKARTA.md").read_bytes(),
        "LICENSES/AGPL-3.0-or-later.txt": (MOOL / "LICENSES/AGPL-3.0-or-later.txt").read_bytes(),
        "LICENSES/CC-BY-SA-4.0.txt": (MOOL / "LICENSES/CC-BY-SA-4.0.txt").read_bytes(),
    }
    parakh = json.loads(Path(parinam).read_text(encoding="utf-8")) if parinam else None
    manifest = {
        "naam": f"ॐ {sanskaran}",
        "dinank": str(date.today()),
        "ikaiyan": len(ikaiyan),
        "prakar_anusar": ginti,
        "srot_anusar": dict(sorted(srot_ginti.items())),
        "parakh": parakh,
        "license": {"code": "AGPL-3.0-or-later", "gyan_aur_samvidhan": "CC-BY-SA-4.0"},
        "sha256": {k: sha(v) for k, v in files.items()},
    }
    if parakh is None:
        print("चेतावनी : --parinam नहीं दिया; MANIFEST में परख के अङ्क नहीं होंगे। "
              "नाम-नीति के अनुसार 'ॐ' नाम से जारी करने से पहले परख आवश्यक है।")
    out = MOOL / "vitaran" / f"om-{sanskaran}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items():
            z.writestr(f"om-{sanskaran}/{k}", v)
        z.writestr(f"om-{sanskaran}/MANIFEST.json", json.dumps(manifest, ensure_ascii=False, indent=1))
    print(f"वितरण तैयार : {out.relative_to(MOOL)} ; {len(ikaiyan)} इकाइयाँ {ginti}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="ॐ : सम्मिलन और वितरण")
    sub = ap.add_subparsers(dest="kaam", required=True)
    s = sub.add_parser("swikar", help="जाँचा हुआ अर्पण ज्ञान-आधार में मिलाओ")
    s.add_argument("folder")
    s.add_argument("--rakho", action="store_true", help="arpan/ का फ़ोल्डर न हटाओ")
    v = sub.add_parser("vitaran", help="संस्करण का पुलिन्दा बनाओ")
    v.add_argument("sanskaran")
    v.add_argument("--parinam", help="model_parakh.py का परिणाम (JSON)")
    a = ap.parse_args(argv)
    if a.kaam == "swikar":
        return swikar(a.folder, hatao=not a.rakho)
    return vitaran(a.sanskaran, a.parinam)


if __name__ == "__main__":
    sys.exit(main())
