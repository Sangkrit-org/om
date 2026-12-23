#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
#
# पाँच मिनट में ॐ : Linux और Mac पर एक कमाण्ड से स्थापना।
#
#   curl -fsSL https://raw.githubusercontent.com/Sangkrit-org/om/main/sthapana/install.sh | bash
#
# विकल्प (वातावरण-चर) :
#   OM_DIR=~/om          ॐ कहाँ रहे (डिफ़ॉल्ट ~/om)
#   OM_MODEL=qwen3:4b-instruct-2507-q4_K_M    मॉडल स्वयं चुनें (डिफ़ॉल्ट : स्मृति के अनुसार अपने-आप)
#   OM_JAANCH=1          केवल जाँच : क्या-क्या है और क्या चाहिए, कुछ इंस्टॉल नहीं
#   OM_HAAN=1            हर प्रश्न का उत्तर "हाँ" मान कर चलें (बिना पूछे)
#
# यह स्क्रिप्ट केवल यह सब करती है, और हर बड़े कदम से पहले पूछती है :
#   1. Python 3.10+, git और Ollama की जाँच (Ollama न हो तो उसकी आधिकारिक स्थापना)
#   2. ॐ का भण्डार OM_DIR में लाना (या पहले से हो तो अद्यतन करना)
#   3. अलग Python वातावरण (venv) और आवश्यक पैकेज
#   4. मॉडल डाउनलोड : शिक्षक (qwen3:8b या qwen3:4b-instruct-2507-q4_K_M) और खोज के लिए bge-m3
#   5. "om" नाम का छोटा आदेश, जिससे ॐ कभी भी खुले
# आपका कोई डेटा कहीं नहीं भेजा जाता; ॐ आपके कम्प्यूटर पर ही चलता है।

set -euo pipefail

BHANDAR="https://github.com/Sangkrit-org/om.git"
OM_DIR="${OM_DIR:-$HOME/om}"
OM_JAANCH="${OM_JAANCH:-0}"
OM_HAAN="${OM_HAAN:-0}"
EMBED="bge-m3"

kaho()   { printf '\n\033[1;33mॐ\033[0m %s\n' "$*"; }
theek()  { printf '  \033[32m✓\033[0m %s\n' "$*"; }
kami()   { printf '  \033[31m✗\033[0m %s\n' "$*"; }
ruko()   { printf '\n\033[31mरुकना पड़ा :\033[0m %s\n' "$*" >&2; exit 1; }

poochho() {
    # poochho "प्रश्न" : हाँ हो तो 0 लौटाता है। पाइप से चलने पर भी कीबोर्ड से पढ़ता है।
    [ "$OM_HAAN" = "1" ] && return 0
    local uttar=""
    if [ -r /dev/tty ]; then
        printf '  %s [हाँ/नहीं] (h/n) : ' "$1" > /dev/tty
        read -r uttar < /dev/tty || uttar=""
    fi
    case "$uttar" in h|H|y|Y|हाँ|हां|ha|haan) return 0 ;; *) return 1 ;; esac
}

smriti_gb() {
    # कुल RAM, GB में (पूर्णाङ्क)
    case "$(uname -s)" in
        Darwin) echo $(( $(sysctl -n hw.memsize) / 1024 / 1024 / 1024 )) ;;
        *)      awk '/MemTotal/ {printf "%d", $2/1024/1024}' /proc/meminfo ;;
    esac
}

khali_gb() {
    # OM_DIR के मूल फ़ोल्डर में खाली जगह, GB में
    local d
    d="$(dirname "$OM_DIR")"
    df -Pk "$d" | awk 'NR==2 {printf "%d", $4/1024/1024}'
}

kaho "पाँच मिनट में ॐ : स्थापना आरम्भ"
echo "  स्थान : $OM_DIR"

# ---------- 1. जाँच ----------
kaho "1. आवश्यक चीज़ों की जाँच"
ram="$(smriti_gb)"
jagah="$(khali_gb)"
if [ -n "${OM_MODEL:-}" ]; then
    model="$OM_MODEL"
elif [ "$ram" -ge 12 ]; then
    model="qwen3:8b"
else
    model="qwen3:4b-instruct-2507-q4_K_M"
fi
echo "  स्मृति (RAM) : ${ram} GB  →  शिक्षक-मॉडल : $model"
echo "  खाली जगह : ${jagah} GB (लगभग 8 GB चाहिए)"
if [ "$ram" -lt 6 ]; then kami "6 GB से कम स्मृति पर ॐ बहुत धीमा चलेगा।"; fi
if [ "$jagah" -lt 8 ]; then kami "खाली जगह कम है; मॉडल डाउनलोड में अड़चन आ सकती है।"; fi

PY=""
for c in python3 python; do
    if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then
        PY="$c"; break
    fi
done
if [ -n "$PY" ]; then theek "Python : $($PY --version 2>&1)"; else kami "Python 3.10 या नया नहीं मिला"; fi
# Mac पर औज़ार न हों, तब भी /usr/bin/git का खोखला नाम रहता है; इसलिए git को चला कर देखते हैं।
GIT=0
if git --version >/dev/null 2>&1; then GIT=1; fi
if [ "$GIT" = "1" ]; then theek "git : $(git --version)"; else kami "git नहीं मिला"; fi
if command -v ollama >/dev/null 2>&1; then theek "Ollama : $(ollama --version 2>/dev/null | head -1)"; else kami "Ollama नहीं मिला"; fi

if [ "$OM_JAANCH" = "1" ]; then
    kaho "केवल जाँच (OM_JAANCH=1) : कुछ इंस्टॉल नहीं किया गया।"
    exit 0
fi

if [ -z "$PY" ] || [ "$GIT" = "0" ]; then
    if [ "$(uname -s)" = "Darwin" ]; then
        # xcode-select से git मिलता है, पर उसका Python प्रायः 3.10 से पुराना होता है।
        chahiye=""
        if [ -z "$PY" ]; then chahiye="Python 3.10 या नया : python.org/downloads से इंस्टॉल करें। "; fi
        if [ "$GIT" = "0" ]; then chahiye="${chahiye}git : Terminal में 'xcode-select --install' चलायें। "; fi
        ruko "${chahiye}फिर नयी Terminal खोल कर यही आदेश दोबारा चलायें।"
    else
        ruko "Python 3.10+ और git चाहिए। Ubuntu/Debian पर : sudo apt install python3 python3-venv git  — फिर यही आदेश दोबारा चलायें।"
    fi
fi
if ! "$PY" -c 'import venv, ensurepip' 2>/dev/null; then
    ruko "Python का venv भाग नहीं मिला। Ubuntu/Debian पर : sudo apt install python3-venv  — फिर यही आदेश दोबारा चलायें।"
fi

if ! command -v ollama >/dev/null 2>&1; then
    if [ "$(uname -s)" = "Darwin" ]; then
        ruko "Ollama चाहिए : ollama.com/download से Mac का Ollama इंस्टॉल करके एक बार खोलें, फिर यही आदेश दोबारा चलायें।"
    fi
    echo "  Ollama, मॉडल चलाने वाला मुक्त स्रोत कार्यक्रम है। उसकी आधिकारिक स्थापना-स्क्रिप्ट (ollama.com/install.sh) चलेगी; उसे sudo (आपका पासवर्ड) चाहिए।"
    poochho "Ollama इंस्टॉल करें?" || ruko "Ollama के बिना ॐ नहीं चल सकता। स्वयं इंस्टॉल करके यही आदेश दोबारा चलायें : ollama.com/download"
    curl -fsSL https://ollama.com/install.sh | sh
    command -v ollama >/dev/null 2>&1 || ruko "Ollama की स्थापना पूरी नहीं हुई।"
fi

# Ollama चल रहा है? न हो तो पृष्ठभूमि में आरम्भ करें।
if ! ollama list >/dev/null 2>&1; then
    (ollama serve >/dev/null 2>&1 &)
    for _ in 1 2 3 4 5 6 7 8 9 10; do sleep 1; ollama list >/dev/null 2>&1 && break; done
    ollama list >/dev/null 2>&1 || ruko "Ollama आरम्भ नहीं हो सका। 'ollama serve' स्वयं चला कर देखें।"
fi
theek "Ollama चल रहा है"

# ---------- 2. भण्डार ----------
kaho "2. ॐ का भण्डार"
if [ -d "$OM_DIR/.git" ]; then
    git -C "$OM_DIR" pull --ff-only --quiet && theek "अद्यतन : $OM_DIR"
elif [ -e "$OM_DIR" ]; then
    ruko "$OM_DIR पहले से है, पर वह ॐ का भण्डार नहीं। OM_DIR=दूसरा-स्थान दे कर चलायें।"
else
    git clone --quiet --depth 1 "$BHANDAR" "$OM_DIR" && theek "लाया गया : $OM_DIR"
fi

# ---------- 3. Python वातावरण ----------
kaho "3. Python वातावरण और पैकेज"
[ -d "$OM_DIR/.venv" ] || "$PY" -m venv "$OM_DIR/.venv"
"$OM_DIR/.venv/bin/python" -m pip install --quiet --upgrade pip
"$OM_DIR/.venv/bin/python" -m pip install --quiet -r "$OM_DIR/requirements.txt"
theek "पैकेज तैयार"

# ---------- 4. मॉडल ----------
kaho "4. मॉडल डाउनलोड ($model और $EMBED) : इंटरनेट की गति के अनुसार कुछ मिनट"
ollama pull "$model"
ollama pull "$EMBED"
theek "मॉडल तैयार"

# ---------- 5. "om" आदेश ----------
kaho "5. 'om' आदेश"
BIN="$HOME/.local/bin"
mkdir -p "$BIN"
cat > "$BIN/om" <<EOF
#!/usr/bin/env bash
# ॐ : एआई शिक्षक आरम्भ करें। अद्यतन के लिए : om अद्यतन
cd "$OM_DIR" || exit 1
if [ "\${1:-}" = "अद्यतन" ] || [ "\${1:-}" = "update" ]; then
    git pull --ff-only && .venv/bin/python -m pip install --quiet -r requirements.txt && echo "ॐ अद्यतन हो गया।"
    exit
fi
ollama list >/dev/null 2>&1 || (ollama serve >/dev/null 2>&1 &)
OM_MODEL="\${OM_MODEL:-$model}" exec .venv/bin/python shikshak.py "gyan/**/*.jsonl"
EOF
chmod +x "$BIN/om"
theek "बना : $BIN/om"
case ":$PATH:" in
    *":$BIN:"*) ;;
    *)
        case "${SHELL:-}" in *zsh) rc="$HOME/.zshrc" ;; *) rc="$HOME/.bashrc" ;; esac
        if poochho "'om' आदेश हर नयी Terminal में चले, इसके लिए $rc में एक पङ्क्ति जोड़ें?"; then
            # shellcheck disable=SC2016
            printf '\n# ॐ : एआई शिक्षक\nexport PATH="$HOME/.local/bin:$PATH"\n' >> "$rc"
            theek "$rc में जोड़ा; नयी Terminal खोलें"
        else
            echo "  तब तक ॐ ऐसे खोलें : $BIN/om"
        fi
        ;;
esac

kaho "स्थापना पूरी! अब ॐ खोलने के लिए लिखें :  om"
echo "  प्रश्न पूछें; बात समाप्त करने के लिए लिखें : बस"
echo "  ॐ आपके कम्प्यूटर पर ही चलता है; पूरी श्रृंखला के उत्तर आगे Sangkrit.net पर ॐ से मिलेंगे।"
