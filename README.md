# ॐ · Om

**मुक्त स्रोत एआई शिक्षक · An open-source AI teacher**

> घर में अभाव नहीं, बाहर का प्रभाव नहीं। · No lack within, no outside influence.

ॐ "ॐ सांकृतम्" पुस्तक-श्रृंखला से जन्मा एक छोटा, स्थानीय, हिन्दी-प्रधान एआई शिक्षक है। वह परिवार के अपने कम्प्यूटर पर चलता है, सीधा उत्तर देने के बजाय सङ्केत दे कर पढ़ाता है, अपने संविधान (`samvidhan.md`) से चलता है, और उसका ज्ञान-आधार पाठकों के अर्पण से बढ़ता है। इसका पूरा परिचय बुद्धिवेद के अध्याय 19 और 20 में है; आगे की योजना [ROADMAP.md](ROADMAP.md) में।

## चलाना · Run

```bash
git clone https://github.com/Sangkrit-org/om.git && cd om
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
# Ollama : ollama.com से इंस्टॉल करें, फिर
ollama pull qwen3:8b && ollama pull bge-m3
python shikshak.py "gyan/**/*.jsonl"
```

कम स्मृति (RAM) वाले कम्प्यूटर पर : `OM_MODEL=qwen3:4b python shikshak.py "gyan/**/*.jsonl"`

## सिखाना · Contribute

- **अर्पण (ज्ञान-पत्रक, प्रश्नोत्तर, संवाद) :** GitHub पर "ॐ के लिए अर्पण" issue-फ़ॉर्म भरें (प्रोग्रामिङ्ग आवश्यक नहीं), या [arpan/README.md](arpan/README.md) की विधि से PR भेजें।
- **ॐ की भूल :** "ॐ की भूल बतायें" issue-फ़ॉर्म।
- विवरण : [CONTRIBUTING.md](CONTRIBUTING.md)। हर योगदानकर्ता का नाम [YOGDANKARTA.md](YOGDANKARTA.md) में।

## परखना · Test

```bash
python -m pytest -q tests                                   # उपकरणों की परख
python upkaran/arpan_jaanch.py arpan/NAMUNA                 # एक अर्पण की स्थिर जाँच
python upkaran/model_parakh.py --arpan arpan/NAMUNA         # मॉडल के साथ साझा परख और सुरक्षा-परख
```

## फ़ोल्डर · Layout

| | |
|---|---|
| `samvidhan.md` | शिक्षक का संविधान |
| `shikshak.py`, `om_pariksha.py`, `suraksha.py` | शिक्षक, साझा परख, सुरक्षा (बुद्धिवेद 19-20) |
| `gyan/` | ज्ञान-आधार |
| `pariksha/` | परख-शाला और सुरक्षा के हमले |
| `arpan/` | जाँच की प्रतीक्षा में अर्पण |
| `upkaran/` | जाँच, सम्मिलन, वितरण, पुस्तक से ज्ञान |
| `.github/` | issue-फ़ॉर्म और स्वचालित जाँच |

## लाइसेंस · Licence

कोड **AGPL-3.0-or-later** (`LICENSE`); ज्ञान-आधार, परख-शाला और संविधान **CC BY-SA 4.0** (`LICENSES/`)। लाइसेंस नामों का अधिकार नहीं देते : [NAME-POLICY.md](NAME-POLICY.md)। केवल परखे हुए, सांकृत द्वारा जारी संस्करण "ॐ x.y" कहलाते हैं। अर्पण करने वाले सांकृत को अपने अर्पण उसकी पुस्तकों में (DRM वाली ई-पुस्तक सहित) उपयोग करने की अतिरिक्त अनुमति भी देते हैं; विवरण CONTRIBUTING.md में।

Code AGPL-3.0-or-later; knowledge, tests and constitution CC BY-SA 4.0. See NAME-POLICY.md for the name "Om".

सम्पर्क · Contact : system@sangkrit.net · [sangkrit.org](https://sangkrit.org)
