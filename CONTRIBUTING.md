# योगदान · Contributing

## तीन ढंग

1. **अर्पण, बिना कोड के :** GitHub पर *New issue › ॐ के लिए अर्पण*। फ़ॉर्म भरें, चारों घोषणाओं पर टिक लगायें। जाँचकर्ता उसे `arpan/` में ले आयेंगे।
2. **अर्पण, PR से :** [arpan/README.md](arpan/README.md) देखें। स्वचालित जाँच (workflow `jaanch`) हर PR पर चलती है और परिणाम PR के *Checks › Summary* में दिखाती है।
3. **भूल, परख-प्रश्न या कोड :** issue या PR। नये परख-प्रश्न का रूप [pariksha/README.md](pariksha/README.md) में।

## नियम

- **निजी जानकारी कभी नहीं :** पूरा नाम, फ़ोन, पता, ईमेल, आधार, विद्यालय का नाम, चित्र। issue सब को दिखते हैं। बच्चे का अर्पण हो, तो माता-पिता पढ़ कर स्वीकृत करें, और वे ही भेजें।
- **DCO :** हर commit के अन्त में `Signed-off-by: नाम <ईमेल>` (`git commit -s`), [DCO.txt](DCO.txt) के अनुसार।
- **लाइसेंस :** कोड AGPL-3.0-or-later; ज्ञान और परख CC BY-SA 4.0।
- **स्रोत :** हर इकाई में `srot` : पुस्तक/अध्याय, या "अपना लिखा"। किसी और की सामग्री केवल तभी, जब उसे इस लाइसेंस में देने का अधिकार हो।
- **छोटे अर्पण :** एक अर्पण में 200 इकाइयों तक।

## आगे क्या होता है

स्थिर जाँच (स्वचालित) → जाँचकर्ता की समीक्षा (7 दिन में पहला उत्तर) → आवश्यक हो तो मॉडल-परख → स्वीकार (`upkaran/sammilan.py swikar`) → अगले संस्करण में शामिल, और आपका नाम [YOGDANKARTA.md](YOGDANKARTA.md) में।

## जाँचकर्ताओं के लिए

```bash
python upkaran/arpan_jaanch.py arpan/<फ़ोल्डर>
python upkaran/model_parakh.py --arpan arpan/<फ़ोल्डर>          # या GitHub Actions › model-parakh
python upkaran/sammilan.py swikar arpan/<फ़ोल्डर>
python upkaran/sammilan.py vitaran 0.2 --parinam parakh_parinam.json
```

मॉडल-परख वाला workflow हमेशा `main` शाखा का कोड चलाता है और PR से केवल अर्पण की डेटा-फ़ाइलें लेता है; किसी अनजान PR का कोड मॉडल-परख में न चलायें।

---

**English, in short:** offer knowledge via the "ॐ के लिए अर्पण" issue form (no code needed) or a PR under `arpan/<YYYY-MM>-<nickname>/` with `data.jsonl` and `ghoshna.md`. Never include personal data. Sign off every commit (DCO). Code is AGPL-3.0-or-later, knowledge CC BY-SA 4.0.
