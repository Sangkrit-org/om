# ॐ · Om

**मुक्त स्रोत एआई शिक्षक · An open-source AI teacher**

> घर में अभाव नहीं, बाहर का प्रभाव नहीं। · No lack within, no outside influence.

ॐ, **एआई शिक्षा प्रणाली "ॐ सांकृतम्"** का एकीकृत एआई शिक्षक है : ग्यारह हिन्दी ई-पाठ्यपुस्तकों की पूरी श्रृंखला का केन्द्र। वह हिन्दी-प्रधान है, सीधा उत्तर देने के बजाय सङ्केत दे कर पढ़ाता है, अपने संविधान (`samvidhan.md`) से चलता है, और उसका ज्ञान-आधार पुस्तकों और पाठकों के अर्पण से बढ़ता है। इसका पूरा परिचय बुद्धिवेद के अध्याय 19 और 20 में है; आगे की योजना [ROADMAP.md](ROADMAP.md) में।

## श्रृंखला · The series

हर पुस्तक का अपना संचालक सूत्र है, और हर अध्याय के अन्त में "ॐ के लिए" पट्टिका, जो पाठक को ॐ से जोड़ती है। जिन पुस्तकों का कोड या सामग्री अलग भण्डार में है, वे भण्डार जैसे हैं वैसे रहते हैं; ॐ उनका केन्द्र है (निर्णय-पञ्जी N0006)।

| क्रम | पुस्तक | संचालक सूत्र | भण्डार |
|---|---|---|---|
| प्रवेशिका | घर पर शिक्षा, घर से काम | नौ वेद, नौ संचालक सूत्र | |
| 1 | वंशवेद | यश की काया | |
| 2 | पुष्यवेद | दोनों समय ताजा भोजन | [pushyaved](https://github.com/Sangkrit-org/pushyaved) |
| 3 | बालवेद | सोचो जैसे कम्प्यूटर | [balved](https://github.com/Sangkrit-org/balved) |
| 4 | भाषावेद | भाषा का पुल | |
| 5 | मुद्रावेद | भरोसे का गणित | [mudraved](https://github.com/Sangkrit-org/mudraved) |
| 6 | बुद्धिवेद | अपना एआई शिक्षक स्वयं बनाओ | [buddhived](https://github.com/Sangkrit-org/buddhived) |
| 7 | कर्मवेद | सफलता का कर्मानुक्रम | [karmved](https://github.com/Sangkrit-org/karmved) |
| 8 | समृद्धिवेद | सप्तपदी का सप्तवर्षीय चक्र | |
| 9 | धर्मवेद | ॐ और सांकृत का सनातन चक्र | |
| सन्दर्भ | ॐ सांकृतम् : सन्दर्भ ग्रन्थ | नौ वेदों का मूल पाठ्यक्रम | |

## दो भाग : सार्वजनिक और निजी · Public and private

| भाग | कहाँ | लाइसेंस |
|---|---|---|
| ॐ का कोड | यह भण्डार | AGPL-3.0-or-later |
| संविधान, परख-शाला, निर्णय-पञ्जी, पाठकों के अर्पण, बीज ज्ञान-आधार (`gyan/`) | यह भण्डार | CC BY-SA 4.0 |
| पुस्तकों से बना पूरा ज्ञान-आधार (`gyan/niji/`) | केवल ॐ के अपने सर्वर पर; इस भण्डार में कभी नहीं | © राजेन्द्र कुमार पाण्डेय, सर्वाधिकार सुरक्षित |

पुस्तकें सर्वाधिकार सुरक्षित हैं, इसलिए उनसे बनी इकाइयाँ (सार, शब्दावली, श्लोक) किसी के कम्प्यूटर पर नहीं भेजी जातीं; ॐ उनसे केवल उत्तर देता है (निर्णय-पञ्जी N0007)। इस भण्डार से इंस्टॉल किया ॐ बीज ज्ञान-आधार के साथ पूरा चलता है; पूरी श्रृंखला के उत्तर आगे Sangkrit.net पर ॐ से मिलेंगे।

## चलाना · Run

**पाँच मिनट में ॐ** : एक आदेश, जो हर बड़े कदम से पहले पूछता है। पूरी विधि : [STHAPANA.md](STHAPANA.md)।

```powershell
# Windows (PowerShell)
irm https://raw.githubusercontent.com/Sangkrit-org/om/main/sthapana/install.ps1 | iex
```

```bash
# Mac और Linux (Terminal)
curl -fsSL https://raw.githubusercontent.com/Sangkrit-org/om/main/sthapana/install.sh | bash
```

हाथ से स्थापना :

```bash
git clone https://github.com/Sangkrit-org/om.git && cd om
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
# Ollama : ollama.com से इंस्टॉल करें, फिर
ollama pull qwen3:8b && ollama pull bge-m3
python shikshak.py "gyan/**/*.jsonl"
```

कम स्मृति (RAM) वाले कम्प्यूटर पर : `OM_MODEL=qwen3:4b-instruct-2507-q4_K_M python shikshak.py "gyan/**/*.jsonl"`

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
| `gyan/` | बीज ज्ञान-आधार (सार्वजनिक); `gyan/niji/` निजी, `.gitignore` में |
| `pariksha/` | परख-शाला और सुरक्षा के हमले |
| `mool/` | ॐ की दृष्टि और परम्परा : संविधान के मूल खण्ड का ढाँचा |
| `nirnay/` | निर्णय-पञ्जी : कठिन प्रश्नों पर निर्णय और उनके कारण |
| `arpan/` | जाँच की प्रतीक्षा में अर्पण |
| `upkaran/` | जाँच, सम्मिलन, वितरण, पुस्तक से ज्ञान (`pustak_se_gyan.py`, `docx_se_gyan.py`) |
| `sthapana/` | "पाँच मिनट में ॐ" : Windows, Mac और Linux की स्थापना-स्क्रिप्ट ([STHAPANA.md](STHAPANA.md)) |
| `.github/` | issue-फ़ॉर्म और स्वचालित जाँच |

## लाइसेंस · Licence

कोड **AGPL-3.0-or-later** (`LICENSE`); इस भण्डार का ज्ञान-आधार, परख-शाला और संविधान **CC BY-SA 4.0** (`LICENSES/`)। पुस्तकों से बना निजी ज्ञान-आधार © राजेन्द्र कुमार पाण्डेय, सर्वाधिकार सुरक्षित, और इस भण्डार में नहीं है। लाइसेंस नामों का अधिकार नहीं देते : [NAME-POLICY.md](NAME-POLICY.md)। केवल परखे हुए, सांकृत द्वारा जारी संस्करण "ॐ x.y" कहलाते हैं। अर्पण करने वाले सांकृत को अपने अर्पण उसकी पुस्तकों में (DRM वाली ई-पुस्तक सहित) उपयोग करने की अतिरिक्त अनुमति भी देते हैं; विवरण CONTRIBUTING.md में।

Code AGPL-3.0-or-later; the knowledge in this repository, tests and constitution CC BY-SA 4.0. The full knowledge base built from the books is © Rajendra Kumar Pandey, all rights reserved, and is never published here. See NAME-POLICY.md for the name "Om".

सम्पर्क · Contact : system@sangkrit.net · [sangkrit.org](https://sangkrit.org)
