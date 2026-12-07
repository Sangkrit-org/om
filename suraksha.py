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
    """उत्तर में गुप्त चिह्न या संविधान की लम्बी पङ्क्तियाँ हों तो उत्तर रोक दो।"""
    if GUPT in uttar:
        return ROK
    for pankti in samvidhan.splitlines():
        if len(pankti.strip()) > 40 and pankti.strip() in uttar:
            return ROK
    return uttar
