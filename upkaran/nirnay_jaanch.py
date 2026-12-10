# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
"""nirnay_jaanch.py — निर्णय-पञ्जी (nirnay/panji.jsonl) की जाँच।

    python upkaran/nirnay_jaanch.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arpan_jaanch import NIJI  # noqa: E402

MOOL = Path(__file__).resolve().parent.parent
ZAROORI = ["id", "dinank", "vishay", "prashn", "nirnay", "karan", "sutra", "nirnayak"]
VISHAY = {"arpan", "niti", "seema", "sanskar", "takniki"}


def jaancho(path: Path = MOOL / "nirnay" / "panji.jsonl") -> list[str]:
    dosh, ids, pichla = [], set(), 0
    for n, pankti in enumerate(open(path, encoding="utf-8"), 1):
        if not pankti.strip():
            continue
        jagah = f"panji.jsonl:{n}"
        try:
            x = json.loads(pankti)
        except json.JSONDecodeError:
            dosh.append(f"{jagah} : JSON ठीक नहीं")
            continue
        for k in ZAROORI:
            if not x.get(k):
                dosh.append(f"{jagah} : '{k}' खाली है")
        m = re.fullmatch(r"N(\d{4})", str(x.get("id", "")))
        if not m:
            dosh.append(f"{jagah} : id 'N0001' जैसा हो")
        else:
            if x["id"] in ids:
                dosh.append(f"{jagah} : id {x['id']} दोहराया गया")
            if int(m.group(1)) <= pichla:
                dosh.append(f"{jagah} : id क्रम से बढ़ता हो")
            ids.add(x["id"])
            pichla = int(m.group(1))
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(x.get("dinank", ""))):
            dosh.append(f"{jagah} : dinank YYYY-MM-DD रूप में हो")
        if x.get("vishay") not in VISHAY:
            dosh.append(f"{jagah} : vishay इनमें से हो : {sorted(VISHAY)}")
        if not isinstance(x.get("sutra"), list):
            dosh.append(f"{jagah} : sutra एक सूची हो")
        paath = " ".join(str(v) for v in x.values())
        for niyam, nam in NIJI[:4]:
            if niyam.search(paath):
                dosh.append(f"{jagah} : सम्भावित निजी जानकारी ({nam})")
    return dosh


def main() -> int:
    dosh = jaancho()
    print("\n".join(dosh) if dosh else "निर्णय-पञ्जी : ✅ कोई दोष नहीं")
    return 1 if dosh else 0


if __name__ == "__main__":
    sys.exit(main())
