#!/usr/bin/env python3
"""
Build Gyeol Flex (SIL OFL 1.1 Merged Variable & Static Font)

Sources (both SIL Open Font License 1.1):
  - Google Sans Flex Variable: Latin, numbers, European/Vietnamese diacritics, core punctuation, 5 axes
  - Pretendard GOV Variable: Hangul (11,172), Hanja/Kanji (7,138), Kana, Greek, Cyrillic, symbols

Weight matching:
  - Google Sans Flex UPM scaled 2000 -> 2048 to match Pretendard GOV (capHeight 1466 vs 1448, within 1.2%)
  - Google Sans Flex wght aligned to [100, 400, 900]
  - Pretendard GOV wght aligned to [100, 400, 930] so normalized +1.0 uses Pretendard's fullest
    designed master (930), tightening SemiBold-Black visual weight parity with Google Sans Flex.

Reserved Font Name compliance:
  - Renamed to 'Gyeol Flex' (PostScript prefix: 'GyeolFlex') to comply with Pretendard's
    Reserved Font Name (RFN) clause under SIL OFL 1.1 Section 3.
"""

import argparse
import os
import shutil
import time
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.varLib.instancer import instantiateVariableFont

PROJECT_ROOT = Path(__file__).resolve().parent
FAMILY_NAME = "Gyeol Flex"
PS_PREFIX = "GyeolFlex"

WEIGHTS = [
    ("Thin", 100, 100),
    ("ExtraLight", 200, 200),
    ("Light", 300, 300),
    ("Regular", 400, 400),
    ("Medium", 500, 500),
    ("SemiBold", 600, 600),
    ("Bold", 700, 700),
    ("ExtraBold", 800, 800),
    ("Black", 900, 900),
]


def set_name_table(font: TTFont, family: str, subfamily: str, ps_name: str, full_name: str, is_variable: bool = False):
    name_table = font["name"]
    if is_variable:
        keep = []
        for r in name_table.names:
            if r.nameID >= 256:
                text = r.toUnicode()
                if text.startswith("GoogleSansFlex-"):
                    r.string = text.replace("GoogleSansFlex-", f"{PS_PREFIX}-", 1).encode(r.getEncoding())
                keep.append(r)
        name_table.names = keep
    else:
        name_table.names = []

    is_ribbi = subfamily in ("Regular", "Bold", "Italic", "Bold Italic")
    if is_ribbi or is_variable:
        legacy_family = family
        legacy_subfamily = subfamily
    else:
        legacy_family = f"{family} {subfamily}"
        legacy_subfamily = "Regular"

    records = {
        0: "Copyright 2015 The Google Sans Flex Authors; Copyright (c) 2021 Kil Hyung-jin. Gyeol Flex derivative licensed under SIL OFL 1.1.",
        1: legacy_family,
        2: legacy_subfamily,
        3: f"1.000;GYFL;{ps_name}",
        4: full_name,
        5: "Version 1.000",
        6: ps_name,
        10: "Open-source merged font combining Google Sans Flex (Latin/Flex axes) and Pretendard GOV (Hangul/CJK/Symbols) under SIL OFL 1.1, renamed Gyeol Flex.",
        13: "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
        14: "https://openfontlicense.org",
        16: family,
        17: subfamily,
    }
    if is_variable:
        records[25] = PS_PREFIX

    for nid, val in records.items():
        name_table.setName(val, nid, 3, 1, 0x409)


def rebuild_cmap(font: TTFont, mapping: dict[int, str]):
    cmap_table = font["cmap"]
    cmap_table.tables = []

    bmp_map = {cp: g for cp, g in mapping.items() if cp <= 0xFFFF}
    has_non_bmp = any(cp > 0xFFFF for cp in mapping)

    st0_4 = CmapSubtable.newSubtable(4)
    st0_4.platformID = 0
    st0_4.platEncID = 3
    st0_4.language = 0
    st0_4.cmap = dict(bmp_map)
    cmap_table.tables.append(st0_4)

    st3_4 = CmapSubtable.newSubtable(4)
    st3_4.platformID = 3
    st3_4.platEncID = 1
    st3_4.language = 0
    st3_4.cmap = dict(bmp_map)
    cmap_table.tables.append(st3_4)

    if has_non_bmp:
        st0_12 = CmapSubtable.newSubtable(12)
        st0_12.platformID = 0
        st0_12.platEncID = 4
        st0_12.language = 0
        st0_12.cmap = dict(mapping)
        cmap_table.tables.append(st0_12)

        st3_12 = CmapSubtable.newSubtable(12)
        st3_12.platformID = 3
        st3_12.platEncID = 10
        st3_12.language = 0
        st3_12.cmap = dict(mapping)
        cmap_table.tables.append(st3_12)


def collect_needed_glyphs(gov_font: TTFont, missing_cps: list[int]) -> list[str]:
    gov_cmap = gov_font.getBestCmap()
    glyf = gov_font["glyf"]
    needed = []
    seen = set()

    def visit(gname: str):
        if gname in seen:
            return
        seen.add(gname)
        g = glyf[gname]
        if g.isComposite():
            for comp in g.components:
                visit(comp.glyphName)
        needed.append(gname)

    for cp in missing_cps:
        visit(gov_cmap[cp])
    return needed


def strip_glyph_instructions(glyph):
    if hasattr(glyph, "program") and glyph.program is not None:
        glyph.program.fromBytecode(b"")


def build_variable(gsf_var: Path, gov_var: Path, var_dir: Path) -> Path:
    t0 = time.time()
    print("[1/5] Loading Google Sans Flex Variable & scaling UPM 2000 -> 2048...")
    gsf = TTFont(gsf_var)
    scale_upem(gsf, 2048)

    print("[2/5] Matching wght axis: GSF [100, 400, 900] <-> Pretendard GOV [100, 400, 930]...")
    gsf = instantiateVariableFont(gsf, {"wght": (100, 400, 900)}, inplace=True)

    gov = TTFont(gov_var)
    gov = instantiateVariableFont(gov, {"wght": (100, 400, 930)}, inplace=True)

    print("[3/5] Merging glyphs, metrics, cmap, and gvar variations...")
    gsf_cmap = dict(gsf.getBestCmap())
    gov_cmap = gov.getBestCmap()

    missing_cps = sorted(cp for cp in gov_cmap if cp not in gsf_cmap)
    needed_gov_glyphs = collect_needed_glyphs(gov, missing_cps)
    print(f"      GSF codepoints: {len(gsf_cmap)}, adding {len(missing_cps)} codepoints ({len(needed_gov_glyphs)} glyphs) from Pretendard GOV")

    if "HVAR" in gsf:
        del gsf["HVAR"]

    glyph_order = list(gsf.getGlyphOrder())
    existing_names = set(glyph_order)
    rename_map = {}
    for orig in needed_gov_glyphs:
        new_name = f"p_{orig}"
        while new_name in existing_names:
            new_name = f"p_{new_name}"
        rename_map[orig] = new_name
        existing_names.add(new_name)

    gsf_glyf = gsf["glyf"]
    gov_glyf = gov["glyf"]
    gsf_hmtx = gsf["hmtx"]
    gov_hmtx = gov["hmtx"]
    gsf_gvar = gsf["gvar"].variations
    gov_gvar = gov["gvar"].variations

    gov_gdef_classes = {}
    if "GDEF" in gov and getattr(gov["GDEF"].table, "GlyphClassDef", None):
        gov_gdef_classes = gov["GDEF"].table.GlyphClassDef.classDefs or {}
    gsf_gdef_classes = None
    if "GDEF" in gsf and getattr(gsf["GDEF"].table, "GlyphClassDef", None):
        gsf_gdef_classes = gsf["GDEF"].table.GlyphClassDef.classDefs

    for orig in needed_gov_glyphs:
        new_name = rename_map[orig]
        glyph_order.append(new_name)

        g = gov_glyf[orig]
        if g.isComposite():
            for comp in g.components:
                comp.glyphName = rename_map[comp.glyphName]
        strip_glyph_instructions(g)
        gsf_glyf[new_name] = g

        gsf_hmtx[new_name] = gov_hmtx[orig]
        gsf_gvar[new_name] = gov_gvar.get(orig, [])

        if gsf_gdef_classes is not None:
            gsf_gdef_classes[new_name] = gov_gdef_classes.get(orig, 1)

    gsf.setGlyphOrder(glyph_order)

    for cp in missing_cps:
        gsf_cmap[cp] = rename_map[gov_cmap[cp]]
    rebuild_cmap(gsf, gsf_cmap)

    os2 = gsf["OS/2"]
    gov_os2 = gov["OS/2"]
    os2.recalcUnicodeRanges(gsf)
    os2.ulCodePageRange1 |= gov_os2.ulCodePageRange1
    os2.ulCodePageRange2 |= gov_os2.ulCodePageRange2

    gsf["post"].formatType = 2.0
    gsf["post"].extraNames = []
    gsf["post"].mapping = {}

    set_name_table(
        gsf,
        family=FAMILY_NAME,
        subfamily="Regular",
        ps_name=f"{PS_PREFIX}-Regular",
        full_name=FAMILY_NAME,
        is_variable=True,
    )

    var_dir.mkdir(parents=True, exist_ok=True)
    out_var = var_dir / f"{PS_PREFIX}-Variable.ttf"
    print(f"[4/5] Saving Variable Font -> {out_var} ...")
    gsf.save(out_var)
    print(f"      Saved {out_var.name} ({out_var.stat().st_size / 1024 / 1024:.2f} MB) in {time.time() - t0:.1f}s")
    return out_var


def build_statics(var_path: Path, static_dir: Path):
    static_dir.mkdir(parents=True, exist_ok=True)
    print("[5/5] Instantiating 9 static weights (opsz=18, wdth=100, ROND=0, slnt=0)...")
    for style_name, wght_val, us_weight in WEIGHTS:
        t0 = time.time()
        f = TTFont(var_path)
        static_f = instantiateVariableFont(
            f,
            {"opsz": 18.0, "wdth": 100.0, "wght": float(wght_val), "ROND": 0.0, "slnt": 0.0},
            inplace=True,
            updateFontNames=False,
        )
        os2 = static_f["OS/2"]
        os2.usWeightClass = us_weight
        fs = os2.fsSelection & ~((1 << 0) | (1 << 5) | (1 << 6))
        mac_style = 0
        if style_name == "Regular":
            fs |= (1 << 6)
        elif style_name == "Bold":
            fs |= (1 << 5)
            mac_style |= (1 << 0)
        os2.fsSelection = fs
        static_f["head"].macStyle = mac_style

        if "STAT" in static_f:
            del static_f["STAT"]

        ps_name = f"{PS_PREFIX}-{style_name}"
        full_name = f"{FAMILY_NAME} {style_name}" if style_name != "Regular" else FAMILY_NAME
        set_name_table(
            static_f,
            family=FAMILY_NAME,
            subfamily=style_name,
            ps_name=ps_name,
            full_name=full_name,
            is_variable=False,
        )

        out_path = static_dir / f"{ps_name}.ttf"
        static_f.save(out_path)
        print(f"      {out_path.name} ({out_path.stat().st_size / 1024 / 1024:.2f} MB) [{time.time() - t0:.1f}s]")


def parse_args():
    parser = argparse.ArgumentParser(description="Build Gyeol Flex Variable & Static TTFs")
    parser.add_argument(
        "--gsf",
        type=Path,
        default=Path(os.environ.get("GSF_VAR", PROJECT_ROOT / "src/gsf/GoogleSansFlex-VariableFont_ROND,opsz,slnt,wdth,wght.ttf")),
        help="Path to Google Sans Flex Variable TTF",
    )
    parser.add_argument(
        "--gov",
        type=Path,
        default=Path(os.environ.get("GOV_VAR", PROJECT_ROOT / "src/pretendard-gov/PretendardGOVVariable.ttf")),
        help="Path to Pretendard GOV Variable TTF",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=PROJECT_ROOT / "GyeolFlex",
        help="Output package directory",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    var_dir = args.out / "Variable"
    static_dir = args.out / "Static"
    if var_dir.exists():
        shutil.rmtree(var_dir)
    if static_dir.exists():
        shutil.rmtree(static_dir)

    var_path = build_variable(args.gsf, args.gov, var_dir)
    build_statics(var_path, static_dir)
    if (PROJECT_ROOT / "LICENSE").is_file():
        shutil.copy2(PROJECT_ROOT / "LICENSE", args.out / "LICENSE.txt")
    print("BUILD COMPLETE!")
