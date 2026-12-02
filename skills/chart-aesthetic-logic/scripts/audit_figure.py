#!/usr/bin/env python3
"""Deterministic PDF/PNG preflight and 2x2 visual audit contact-sheet generator.

Usage:
    python scripts/audit_figure.py figure.pdf --target-width-in 3.5 --out /tmp/audit.png
    python scripts/audit_figure.py figure.png --out /tmp/audit.png

Exit codes:
    0: All hard preflight checks passed (visual inspection still required).
    1: One or more hard preflight checks failed (Type 3 font, unembedded font,
       or physical width mismatch beyond tolerance).
    2: Missing input file or required rendering backend.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Machado, Oliveira, & Fernandes (2009) severity-1.0 linear-sRGB CVD matrices
MACHADO_DEUTERANOPIA = np.array(
    [
        [0.367322, 0.860646, -0.227968],
        [0.280085, 0.672501, 0.047413],
        [-0.011820, 0.042940, 0.968881],
    ],
    dtype=np.float32,
)

MACHADO_PROTANOPIA = np.array(
    [
        [0.152286, 1.052583, -0.204868],
        [0.114503, 0.786281, 0.099216],
        [-0.003882, -0.048116, 1.051998],
    ],
    dtype=np.float32,
)


@dataclass
class AuditReport:
    width_in: float | None = None
    height_in: float | None = None
    page_count: int | None = None
    fonts: list[dict[str, str]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def srgb_to_linear(arr: np.ndarray) -> np.ndarray:
    """Convert normalized [0, 1] sRGB array to linear light."""
    return np.where(arr <= 0.04045, arr / 12.92, ((arr + 0.055) / 1.055) ** 2.4)


def linear_to_srgb(arr: np.ndarray) -> np.ndarray:
    """Convert normalized [0, 1] linear light array back to sRGB."""
    clipped = np.clip(arr, 0.0, 1.0)
    return np.where(
        clipped <= 0.0031308,
        clipped * 12.92,
        1.055 * (clipped ** (1.0 / 2.4)) - 0.055,
    )


def simulate_grayscale(rgb_u8: np.ndarray) -> np.ndarray:
    """Compute perceptually accurate Rec.709 luminance grayscale via linear sRGB."""
    lin = srgb_to_linear(rgb_u8.astype(np.float32) / 255.0)
    lum = 0.2126 * lin[..., 0] + 0.7152 * lin[..., 1] + 0.0722 * lin[..., 2]
    gray_srgb = linear_to_srgb(lum)
    gray_u8 = np.clip(np.round(gray_srgb * 255.0), 0, 255).astype(np.uint8)
    return np.stack([gray_u8, gray_u8, gray_u8], axis=-1)


def simulate_cvd(rgb_u8: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Simulate color-vision deficiency in linear sRGB space."""
    lin = srgb_to_linear(rgb_u8.astype(np.float32) / 255.0)
    transformed = np.tensordot(lin, matrix.T, axes=1)
    out_srgb = linear_to_srgb(transformed)
    return np.clip(np.round(out_srgb * 255.0), 0, 255).astype(np.uint8)


def inspect_pdf(
    pdf_path: Path,
    target_width_in: float | None,
    width_tol_pct: float,
) -> AuditReport:
    """Run deterministic geometry and font checks on a PDF artifact."""
    report = AuditReport()

    if shutil.which("pdfinfo") and shutil.which("pdffonts"):
        info = subprocess.run(
            ["pdfinfo", str(pdf_path)], capture_output=True, text=True, check=True
        ).stdout
        pages_m = re.search(r"Pages:\s+(\d+)", info)
        if pages_m:
            report.page_count = int(pages_m.group(1))
            if report.page_count != 1:
                report.warnings.append(
                    f"PDF has {report.page_count} pages (expected 1 standalone figure)."
                )

        size_m = re.search(r"Page size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts", info)
        if size_m:
            report.width_in = float(size_m.group(1)) / 72.0
            report.height_in = float(size_m.group(2)) / 72.0

        fonts_out = subprocess.run(
            ["pdffonts", str(pdf_path)], capture_output=True, text=True, check=True
        ).stdout
        for line in fonts_out.splitlines()[2:]:
            if not line.strip():
                continue
            # pdffonts columns: name, type, encoding, emb, sub, uni, object ID
            m = re.match(
                r"^(?P<name>.+?)\s+(?P<type>Type\s+\d+[A-Za-z]*|TrueType|CID\s+\S+)\s+"
                r"(?P<enc>\S+)\s+(?P<emb>yes|no)\s+(?P<sub>yes|no)\s+(?P<uni>yes|no)",
                line.strip(),
            )
            if not m:
                continue
            entry = m.groupdict()
            report.fonts.append(entry)
            if entry["type"].lower().startswith("type 3"):
                report.errors.append(
                    f"Type 3 bitmap font detected: {entry['name']} "
                    "(set pdf.fonttype=42 in Matplotlib or fix TeX font map)."
                )
            if entry["emb"] != "yes":
                report.errors.append(f"Unembedded font detected: {entry['name']}.")
    else:
        try:
            import fitz  # type: ignore[import-not-found]
        except ImportError:
            report.warnings.append(
                "Neither poppler (pdfinfo/pdffonts) nor PyMuPDF (fitz) found; "
                "PDF font and geometry checks skipped."
            )
            return report

        with fitz.open(pdf_path) as doc:
            report.page_count = len(doc)
            if report.page_count != 1:
                report.warnings.append(
                    f"PDF has {report.page_count} pages (expected 1 standalone figure)."
                )
            rect = doc[0].rect
            report.width_in = rect.width / 72.0
            report.height_in = rect.height / 72.0
            for f in doc[0].get_fonts(full=True):
                ftype, fname = str(f[2]), str(f[3])
                report.fonts.append({"name": fname, "type": ftype, "emb": "unknown"})
                if "type3" in ftype.lower() or "type 3" in ftype.lower():
                    report.errors.append(f"Type 3 bitmap font detected: {fname}.")

    if target_width_in is not None and report.width_in is not None:
        rel_diff_pct = abs(report.width_in - target_width_in) / target_width_in * 100.0
        if rel_diff_pct > width_tol_pct:
            report.errors.append(
                f"Exported width {report.width_in:.3f} in deviates {rel_diff_pct:.1f}% "
                f"from target {target_width_in:.3f} in (limit ±{width_tol_pct:.1f}%). "
                "Avoid bbox_inches='tight' scaling drift; set exact figsize + layout='constrained'."
            )

    return report


def rasterize_input(path: Path, dpi: int) -> Image.Image:
    """Render PDF page 1 or load raster image as RGB Pillow Image."""
    if path.suffix.lower() != ".pdf":
        with Image.open(path) as img:
            rgba = img.convert("RGBA")
            bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
            return Image.alpha_composite(bg, rgba).convert("RGB")

    if shutil.which("pdftoppm"):
        with tempfile.TemporaryDirectory() as tmpdir:
            out_prefix = Path(tmpdir) / "page"
            subprocess.run(
                [
                    "pdftoppm",
                    "-png",
                    "-r",
                    str(dpi),
                    "-singlefile",
                    str(path),
                    str(out_prefix),
                ],
                check=True,
                capture_output=True,
            )
            with Image.open(out_prefix.with_suffix(".png")) as img:
                return img.convert("RGB")

    try:
        import fitz  # type: ignore[import-not-found]
    except ImportError as exc:
        raise RuntimeError(
            "Cannot rasterize PDF: install poppler-utils (pdftoppm) or PyMuPDF (pymupdf)."
        ) from exc

    with fitz.open(path) as doc:
        pix = doc[0].get_pixmap(dpi=dpi, alpha=False)
        return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def build_contact_sheet(img: Image.Image, out_path: Path) -> None:
    """Generate a 2x2 diagnostic sheet: Original+CropBox, Grayscale, Deuteranopia, Protanopia."""
    rgb = np.asarray(img, dtype=np.uint8)
    h, w, _ = rgb.shape

    panels = [
        ("Original (red = exact CropBox)", img.copy(), True),
        ("Perceptual Grayscale (Rec.709 linear)", Image.fromarray(simulate_grayscale(rgb)), False),
        ("Deuteranopia (Machado 2009)", Image.fromarray(simulate_cvd(rgb, MACHADO_DEUTERANOPIA)), False),
        ("Protanopia (Machado 2009)", Image.fromarray(simulate_cvd(rgb, MACHADO_PROTANOPIA)), False),
    ]

    pad = 20
    header_h = 28
    cell_w = w + 2 * pad
    cell_h = h + header_h + 2 * pad
    sheet = Image.new("RGB", (cell_w * 2, cell_h * 2), (245, 245, 245))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for idx, (label, panel_img, draw_cropbox) in enumerate(panels):
        row, col = divmod(idx, 2)
        x0 = col * cell_w + pad
        y0 = row * cell_h + pad
        draw.text((x0, y0 + 4), label, fill=(20, 20, 20), font=font)
        img_y = y0 + header_h
        sheet.paste(panel_img, (x0, img_y))
        border_color = (220, 38, 38) if draw_cropbox else (180, 180, 180)
        draw.rectangle([x0, img_y, x0 + w - 1, img_y + h - 1], outline=border_color, width=2)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit academic figure PDF/PNG artifacts.")
    parser.add_argument("input", type=Path, help="Path to exported PDF or PNG figure.")
    parser.add_argument(
        "--target-width-in",
        type=float,
        default=None,
        help="Expected physical column width in inches (e.g., 3.5 or 7.16).",
    )
    parser.add_argument(
        "--width-tol-pct",
        type=float,
        default=3.0,
        help="Allowed percentage deviation from target width (default: 3.0%%).",
    )
    parser.add_argument("--dpi", type=int, default=240, help="Rasterization DPI for visual sheet.")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("/tmp/figure_audit.png"),
        help="Output path for the 2x2 diagnostic contact sheet.",
    )
    args = parser.parse_args()

    if not args.input.exists():
        print(f"[ERROR] File not found: {args.input}", file=sys.stderr)
        return 2

    report = AuditReport()
    if args.input.suffix.lower() == ".pdf":
        report = inspect_pdf(args.input, args.target_width_in, args.width_tol_pct)
        if report.width_in is not None and report.height_in is not None:
            print(
                f"[INFO] Physical size: {report.width_in:.3f} in x {report.height_in:.3f} in "
                f"({report.width_in * 72:.1f} pt x {report.height_in * 72:.1f} pt)"
            )
        print(f"[INFO] Fonts detected: {len(report.fonts)}")
    else:
        with Image.open(args.input) as img_meta:
            print(f"[INFO] Raster size: {img_meta.width} x {img_meta.height} px")

    try:
        rendered = rasterize_input(args.input, args.dpi)
        build_contact_sheet(rendered, args.out)
        print(f"[INFO] 2x2 visual audit saved to: {args.out}")
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2

    for w in report.warnings:
        print(f"[WARN] {w}")
    for e in report.errors:
        print(f"[FAIL] {e}", file=sys.stderr)

    if report.errors:
        print("[RESULT] FAILED preflight gate. Fix errors above before finalizing.", file=sys.stderr)
        return 1

    print("[RESULT] PASSED deterministic preflight. Inspect the 2x2 visual sheet for layout/CVD issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
