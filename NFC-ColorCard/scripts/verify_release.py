#!/usr/bin/env python3
"""Validate the public NFC color-card release using only the standard library."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts" / "color-0.6mm"
PROJECT = ARTIFACTS / "PCB_color_0p6mm_generic.epro2"
GERBER = ARTIFACTS / "Gerber_NFC_color_0p6mm_generic.zip"
CHECK_OUTPUT = ROOT / "checks" / "release_check.json"

REQUIRED_GERBER = {
    "Gerber_TopLayer.GTL",
    "Gerber_BottomLayer.GBL",
    "Gerber_TopSilkscreenLayer.GTO",
    "Gerber_BottomSilkscreenLayer.GBO",
    "Gerber_TopSolderMaskLayer.GTS",
    "Gerber_BottomSolderMaskLayer.GBS",
    "Gerber_TopPasteMaskLayer.GTP",
    "Gerber_BottomPasteMaskLayer.GBP",
    "Gerber_BoardOutlineLayer.GKO",
    "Drill_PTH_Through.DRL",
    "Drill_NPTH_Through.DRL",
    "Drill_PTH_Through_Via.DRL",
    "Fabrication_ColorfulTopSilkscreen.FCTS",
    "Fabrication_ColorfulBottomSilkscreen.FCBS",
    "Fabrication_ColorfulBoardOutlineLayer.FCBO",
    "Fabrication_ColorfulBoardOutlineMark.FCBM",
}

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def gerber_bounds(text: str) -> tuple[float, float, float, float]:
    points = [
        (int(x) / 1e5, int(y) / 1e5)
        for x, y in re.findall(r"X(-?\d+)Y(-?\d+)D0[123]\*", text)
    ]
    if not points:
        raise AssertionError("No coordinates found in board outline")
    xs, ys = zip(*points)
    return min(xs), min(ys), max(xs), max(ys)


def verify_archive() -> dict:
    assert PROJECT.is_file(), PROJECT
    assert GERBER.is_file(), GERBER
    assert PROJECT.stat().st_size > 1_000_000
    assert GERBER.stat().st_size > 1_000_000

    with ZipFile(GERBER) as archive:
        assert archive.testzip() is None
        missing = REQUIRED_GERBER - set(archive.namelist())
        assert not missing, f"missing Gerber entries: {sorted(missing)}"

        gko = archive.read("Gerber_BoardOutlineLayer.GKO").decode("ascii")
        x0, y0, x1, y1 = gerber_bounds(gko)
        panel_width = round(x1 - x0, 3)
        panel_height = round(y1 - y0, 3)
        assert abs(panel_width - 80.0) < 0.01, panel_width
        assert abs(panel_height - 74.0) < 0.01, panel_height
        assert "Board Size: 80mm x 50mm" in gko
        assert "Panelized Board Size: 80mm x 74mm" in gko

        top_color = archive.read("Fabrication_ColorfulTopSilkscreen.FCTS")
        bottom_color = archive.read("Fabrication_ColorfulBottomSilkscreen.FCBS")
        assert len(top_color) > 1_000_000 and not top_color.startswith(b"G04")
        assert len(bottom_color) > 1_000_000 and not bottom_color.startswith(b"G04")

        bottom_silk = archive.read("Gerber_BottomSilkscreenLayer.GBO").decode("ascii")
        assert "Personal identifier removed from generic release." in bottom_silk
        assert "G04 Text Start*" not in bottom_silk

        drills = archive.read("Drill_PTH_Through.DRL").decode("ascii")
        vias = archive.read("Drill_PTH_Through_Via.DRL").decode("ascii")
        via_points = re.findall(r"^X(-?[\d.]+)Y(-?[\d.]+)", vias, re.M)
        assert len(via_points) == 2, via_points

    with ZipFile(PROJECT) as archive:
        assert archive.testzip() is None
        epru = next((name for name in archive.namelist() if name.endswith(".epru")), None)
        assert epru, "missing editable EDA document"
        text = archive.read(epru).decode("utf-8-sig")
        assert '"text":""' in text

    with (ROOT / "manufacturing" / "BOM_NFC_UTF8_20261212.csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        bom = list(csv.DictReader(stream))
    with (ROOT / "manufacturing" / "CPL_NFC_UTF8_20261212.csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        cpl = list(csv.DictReader(stream))
    assert len(bom) == 1 and bom[0]["Designator"] == "U2"
    assert bom[0]["Manufacturer Part"] == "ST25DV04KC-IE8C3"
    assert len(cpl) == 1 and cpl[0]["Designator"] == "U2"
    assert cpl[0]["Layer"] == "T" and cpl[0]["Rotation"] == "0"

    thickness_rows = list(
        csv.DictReader(
            (ROOT / "manufacturing" / "封装厚度预算_0p6mm.csv").open(
                encoding="utf-8-sig", newline=""
            )
        )
    )
    total = next(row for row in thickness_rows if row["层/项目"] == "合计")
    assert abs(float(total["名义厚度mm"]) - 1.8) < 1e-9
    assert abs(float(total["采购/制造上限mm"]) - 1.98) < 1e-9

    result = {
        "status": "pass",
        "project": str(PROJECT.relative_to(ROOT)).replace("\\", "/"),
        "project_sha256": sha256(PROJECT),
        "gerber": str(GERBER.relative_to(ROOT)).replace("\\", "/"),
        "gerber_sha256": sha256(GERBER),
        "board_mm": [80.0, 50.0],
        "panel_mm": [panel_width, panel_height],
        "layers": 2,
        "pcb_thickness_mm": 0.6,
        "color_files_native": True,
        "personal_identifier_removed": True,
        "bom_cpl_consistent": True,
        "card_thickness_nominal_mm": 1.8,
        "card_thickness_limit_mm": 1.98,
        "rf_physically_validated": False,
        "finishing_validated": False,
        "order_submitted": False,
    }
    return result


def main() -> None:
    result = verify_archive()
    CHECK_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    CHECK_OUTPUT.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
