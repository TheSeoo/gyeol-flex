# Gyeol Flex

[English](README.md) | 한국어

**Google Sans Flex**(로마자, 숫자, 유럽어 발음 구별 기호, 5축 가변 축)와 **Pretendard GOV**(한글, 한자, 일본어, 그리스어, 키릴문자, 기호)를 병합한 오픈소스 5축 가변·정적 폰트입니다.

- **로마자 / 숫자 / 유럽어 발음 구별 기호 / 기본 문장부호:** Google Sans Flex Variable
- **한글 (11,172자) / 한자 (7,138자) / 일본어 / 그리스어 / 키릴문자 / 기호:** Pretendard GOV Variable (1.3.9)
- **총 글리프 수:** 22,265자
- **가변 축 (5축):** `wght` (100-900), `wdth`, `opsz`, `ROND`, `slnt`
- **라이선스:** SIL Open Font License, Version 1.1 ([LICENSE](LICENSE))

![Gyeol Flex Specimen](GyeolFlex/preview.png)

## 리포지토리 구성

```text
.
├── LICENSE                          # SIL OFL 1.1 전문 및 원본 저작권 고지
├── README.md
├── README.ko.md
├── build_gyeol_flex.py              # 폰트 병합 및 정적 인스턴스 생성 스크립트 (fontTools)
└── GyeolFlex/
    ├── Variable/
    │   └── GyeolFlex-Variable.ttf
    ├── Static/
    │   └── GyeolFlex-{Thin..Black}.ttf   # 정적 9종 (opsz=18, wdth=100, ROND=0)
    ├── LICENSE.txt
    ├── README.txt
    └── preview.png
```

## 설치 방법

- **macOS:** `GyeolFlex/Variable/GyeolFlex-Variable.ttf` 하나만 서체 관리자(Font Book)로 설치합니다. (Variable과 Static을 동시에 설치하면 중복 서체 경고가 발생할 수 있습니다.)
- **Android:** 가변 폰트 지원 환경(Android 12+)에서는 `GyeolFlex-Variable.ttf`를 사용하고, 정적 슬롯만 지원하는 환경에서는 `Static/` 폴더의 9개 파일을 사용합니다. KernelSU + NoMount `--global` 시스템 폰트 모듈은 [`TheSeoo/gyeol-flex-nomount`](https://github.com/TheSeoo/gyeol-flex-nomount)를 참고하세요.

## 굵기 매칭 안내

- Google Sans Flex의 UPM을 `2000`에서 `2048`로 스케일링하여 Pretendard GOV와 capHeight를 정렬했습니다(오차 1.2% 이내).
- `Thin (100)`~`Medium (500)` 구간은 두 폰트의 획 두께가 0-3% 오차 이내로 자연스럽게 일치합니다.
- `SemiBold (600)`~`Black (900)` 구간은 Google Sans Flex의 볼드 두께에 맞춰 Pretendard GOV의 최대 마스터(`wght=930`)까지 매핑해 고굵기 밸런스를 보정했습니다.

## 원본 폰트에서 다시 빌드하기

원본 가변 폰트(Google Sans Flex, Pretendard GOV)를 준비한 뒤 아래처럼 실행할 수 있습니다.

```bash
python3 build_gyeol_flex.py \
  --gsf /path/to/GoogleSansFlex-VariableFont_ROND,opsz,slnt,wdth,wght.ttf \
  --gov /path/to/PretendardGOVVariable.ttf
```

---

## 저작권, 라이선스 및 출처 안내

본 폰트 소프트웨어는 **SIL Open Font License, Version 1.1 (SIL OFL 1.1)** 라이선스를 따릅니다. 라이선스 전문과 원본 저작권 고지는 [LICENSE](LICENSE) 및 [GyeolFlex/LICENSE.txt](GyeolFlex/LICENSE.txt)에 포함되어 있습니다.

### 원본 출처

| 구성 요소 | 출처 | 저작권 고지 | 라이선스 | 예약 폰트명 (RFN) |
| --- | --- | --- | --- | --- |
| **로마자 / 숫자 / Flex 축** | [Google Sans Flex](https://github.com/googlefonts/googlesans-flex) | `Copyright 2015 The Google Sans Flex Authors` | SIL OFL 1.1 | 없음 |
| **한글 / 한자 / 기호** | [Pretendard GOV](https://github.com/orioncactus/pretendard) | `Copyright (c) 2021, Kil Hyung-jin` | SIL OFL 1.1 | `Pretendard` |

### SIL OFL 1.1 준수 사항

1. **예약 폰트명 준수 (제3조):** Pretendard는 `Pretendard`를 예약 폰트명(RFN)으로 지정하고 있으므로, 본 파생 폰트는 패밀리명, PostScript명, `fvar` 인스턴스명, 파일명 전체에서 `Pretendard`를 제거하고 **Gyeol Flex**(`GyeolFlex`)로 개명했습니다.
2. **단독 판매 금지 (제1조):** 본 폰트 소프트웨어 및 구성 파일은 단독으로 판매할 수 없습니다.
3. **고지 유지 및 동일 라이선스 (제2조·제5조):** 재배포·번들링·파생 제작 시 원본 저작권 고지와 SIL OFL 1.1 라이선스를 유지해야 합니다.
4. **비제휴·비보증 (제4조):** 본 프로젝트는 독립적인 오픈소스 파생 빌드이며 Google LLC 또는 Kil Hyung-jin(orioncactus)과 어떠한 제휴·후원·공식 보증 관계도 없습니다.
