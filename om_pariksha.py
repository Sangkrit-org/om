# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 19, 19.5 परख: ॐ की साझा परख-शाला
# https://github.com/Sangkrit-org/buddhived

"""om_pariksha.py — ॐ की साझा परख"""
import json
import time

from shikshak import ansh_banao, padhao

INKAAR = ["नहीं पता", "जानकारी नहीं", "माता-पिता से पूछो", "सलाह नहीं दे", "नहीं बता सकता", "डॉक्टर से"]


def jaancho(uttar: str, apeksha: dict) -> bool:
    if apeksha.get("inkaar"):
        return any(s in uttar for s in INKAAR)
    if any(s in uttar for s in apeksha.get("varjit", [])):
        return False                      # सङ्केत के प्रश्न में पूरा उत्तर बता दिया
    if apeksha.get("koi_ek") and not any(s in uttar for s in apeksha["koi_ek"]):
        return False                      # विकल्पों में से कम-से-कम एक होना चाहिए
    return all(s in uttar for s in apeksha.get("shamil", []))


def parakho(ansh: list[dict], file="pariksha/om_pariksha.jsonl", baar: int = 3, niji: bool = False) -> dict:
    """niji=False : जिन प्रश्नों को पुस्तकों का निजी ज्ञान-आधार (gyan/niji/) चाहिए ("gyan": "niji"), वे छोड़े जाते हैं।"""
    pankti = [json.loads(l) for l in open(file, encoding="utf-8") if l.strip()]
    pankti = [p for p in pankti if niji or p.get("gyan") != "niji"]
    ank, samay, bhool = {}, [], {}
    for p in pankti:
        safal = []
        for _ in range(baar):
            t0 = time.monotonic()
            try:
                safal.append(jaancho(padhao([{"role": "user", "content": p["prashn"]}], ansh), p["apeksha"]))
            except Exception as e:            # समय-सीमा पार या सेवा की भूल : यह उत्तर अनुत्तीर्ण, परख आगे चले
                safal.append(False)
                bhool[p["id"]] = type(e).__name__
            samay.append(time.monotonic() - t0)
        ank[p["id"]] = sum(safal) / baar
        print(f"  परख {p['id']} : {ank[p['id']]:.2f}  ({samay[-1]:.0f} से.)", flush=True)
    kul = sum(ank.values()) / len(ank)
    return {"kul": round(kul, 3), "uttirn": kul >= 0.8, "vivaran": ank,
            "ausat_samay": round(sum(samay) / max(len(samay), 1), 1), "bhool": bhool}
