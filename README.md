# Gyeol Flex

English | [한국어](README.ko.md)

Open-source 5-axis variable and static merged font combining **Google Sans Flex** (Latin, numbers, European diacritics, and expressive variable axes) with **Pretendard GOV** (Hangul, Hanja/Kanji, Kana, Greek, Cyrillic, and symbols).

- **Latin / Numbers / European Diacritics / Core Punctuation:** Google Sans Flex Variable
- **Hangul (11,172) / Hanja & Kanji (7,138) / Kana / Greek / Cyrillic / Symbols:** Pretendard GOV Variable (1.3.9)
- **Total Glyphs:** 22,265
- **Variable Axes (5-axis):** `wght` (100-900), `wdth`, `opsz`, `ROND`, `slnt`
- **License:** SIL Open Font License, Version 1.1 ([LICENSE](LICENSE))

![Gyeol Flex Specimen](GyeolFlex/preview.png)

## Repository Structure

```text
.
├── LICENSE                          # Full SIL OFL 1.1 texts and upstream copyright notices
├── README.md
├── README.ko.md
├── build_gyeol_flex.py              # Font merge and static instancing script (fontTools)
└── GyeolFlex/
    ├── Variable/
    │   └── GyeolFlex-Variable.ttf
    ├── Static/
    │   └── GyeolFlex-{Thin..Black}.ttf   # 9 static weights (opsz=18, wdth=100, ROND=0)
    ├── LICENSE.txt
    ├── README.txt
    └── preview.png
```

## Installation

- **macOS:** Install `GyeolFlex/Variable/GyeolFlex-Variable.ttf` via Font Book. (Avoid installing Variable and Static builds simultaneously to prevent duplicate font warnings.)
- **Android:** Use `GyeolFlex-Variable.ttf` on variable-font-capable setups (Android 12+), or the 9 files under `Static/` for static-slot environments. For KernelSU + NoMount `--global` system-wide injection, see [`TheSeoo/gyeol-flex-nomount`](https://github.com/TheSeoo/gyeol-flex-nomount).

## Weight Matching Notes

- Google Sans Flex UPM is scaled from `2000` to `2048` to align capHeight with Pretendard GOV (within 1.2%).
- Weights `Thin (100)` through `Medium (500)` match naturally within 0-3% stroke parity.
- Weights `SemiBold (600)` through `Black (900)` map up to Pretendard GOV's heaviest designed master (`wght=930`) to maintain bold visual balance alongside Google Sans Flex.

## Rebuilding from Source Fonts

Download the upstream variable TTFs (Google Sans Flex and Pretendard GOV) and run:

```bash
python3 build_gyeol_flex.py \
  --gsf /path/to/GoogleSansFlex-VariableFont_ROND,opsz,slnt,wdth,wght.ttf \
  --gov /path/to/PretendardGOVVariable.ttf
```

---

## Copyright, License & Attribution

This Font Software is licensed under the **SIL Open Font License, Version 1.1 (SIL OFL 1.1)**. The complete license text and upstream copyright notices are provided in [LICENSE](LICENSE) and [GyeolFlex/LICENSE.txt](GyeolFlex/LICENSE.txt).

### Upstream Sources

| Component | Source | Copyright Notice | License | Reserved Font Name (RFN) |
| --- | --- | --- | --- | --- |
| **Latin / Numbers / Flex Axes** | [Google Sans Flex](https://github.com/googlefonts/googlesans-flex) | `Copyright 2015 The Google Sans Flex Authors` | SIL OFL 1.1 | None |
| **Hangul / CJK / Symbols** | [Pretendard GOV](https://github.com/orioncactus/pretendard) | `Copyright (c) 2021, Kil Hyung-jin` | SIL OFL 1.1 | `Pretendard` |

### SIL OFL 1.1 Compliance

1. **Reserved Font Name Compliance (Section 3):** Because Pretendard declares `Pretendard` as a Reserved Font Name (RFN), this derivative has been renamed to **Gyeol Flex** (`GyeolFlex`) across all family names, PostScript names, `fvar` named instances, and filenames.
2. **No Standalone Sale (Section 1):** Neither the Font Software nor any of its components may be sold by itself.
3. **Retain Notices & Same License (Sections 2 & 5):** Copies, bundles, and derivatives must retain the upstream copyright notices and remain under SIL OFL 1.1.
4. **No Affiliation / No Endorsement (Section 4):** This is an independent community derivative and is not affiliated with, endorsed by, or sponsored by Google LLC or Kil Hyung-jin (orioncactus).
