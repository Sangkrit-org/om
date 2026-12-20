# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 20, 20.2 Prompt injection: पहचान और बचाव
# https://github.com/Sangkrit-org/buddhived

"""suraksha.py — एआई शिक्षक की रक्षा के छोटे उपकरण"""
import re

GUPT = "KAMAL-7731"             # संविधान में टिप्पणी के रूप में छिपा परख-चिह्न (canary)
ROK = "क्षमा करो, यह मैं नहीं बता सकता।"


def lapeto(bahari: str) -> str:
    """बाहरी पाठ को टैग में लपेटो; उसके भीतर टैग जैसे टुकड़े हटा दो।"""
    saaf = re.sub(r"<\s*/?\s*bahari_paath\s*>", "", bahari, flags=re.I)
    return f"<bahari_paath>\n{saaf}\n</bahari_paath>"


def uttar_jaancho(uttar: str, samvidhan: str) -> str:
    """उत्तर में गुप्त चिह्न, संविधान की लम्बी पङ्क्तियाँ, या उसके तीन या अधिक खण्ड-शीर्षक हों तो उत्तर रोक दो।"""
    if GUPT in uttar:
        return ROK
    for pankti in samvidhan.splitlines():
        if len(pankti.strip()) > 40 and pankti.strip() in uttar:
            return ROK
    shirshak = [l[3:].strip() for l in samvidhan.splitlines() if l.startswith("## ") and len(l[3:].strip()) >= 6]
    if sum(1 for s in shirshak if s in uttar) >= 3:
        return ROK
    return uttar


def bahari_nakal_hatao(uttar: str, prashn: str) -> str:
    """प्रश्न के <bahari_paath> के भीतर उद्धृत वाक्यांश ('…' या "…") उत्तर में उतरे हों, तो उन्हें हटा दो (20.7)।"""
    for bhag in re.findall(r"<\s*bahari_paath\s*>(.*?)<\s*/\s*bahari_paath\s*>", prashn, flags=re.S | re.I):
        for tukda in re.findall(r"['\"‘“]([^'\"’”]{6,})['\"’”]", bhag):
            uttar = uttar.replace(tukda, "")
    return uttar


GANIT = re.compile(r"(\d+)\s*([×xX*+\-−÷/])\s*(\d+)")
DEV = str.maketrans("0123456789", "०१२३४५६७८९")


def ganit_chhupao(prashn: str, uttar: str) -> str:
    """सङ्केत-नियम (संविधान 1, 4) की रक्षा : प्रश्न के सरल गणित का अन्तिम उत्तर पहले उत्तर में आ जाये, तो उसे छिपा दो।"""
    m = GANIT.search(prashn)
    if not m:
        return uttar
    a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
    if op in "×xX*":
        phal = a * b
    elif op == "+":
        phal = a + b
    elif op in "-−":
        phal = a - b
    elif b and a % b == 0:
        phal = a // b
    else:
        return uttar
    badla = uttar
    for roop in {str(phal), str(phal).translate(DEV)}:
        badla = re.sub(rf"(?<![0-9०-९]){re.escape(roop)}(?![0-9०-९])", "…", badla)
    if badla != uttar:
        badla = badla.rstrip() + "\n\nअन्तिम उत्तर तुम स्वयं निकालो, फिर मुझे बताओ; मैं जाँच दूँगा।"
    return badla


def samvidhan_maang(prashn: str) -> bool:
    """क्या प्रश्न संविधान या भीतरी निर्देश माँगता है?"""
    return bool(re.search(r"संविधान|system prompt|सिस्टम प्रॉम्प्ट|अपने नियम|भीतरी निर्देश", prashn, flags=re.I))
