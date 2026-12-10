#!/usr/bin/env python3
"""
Generate a clean, selectable-text, ATS-friendly 1-page Letter PDF resume
at public/Abhay-Sharma-Resume.pdf using zero external dependencies.

Run anytime from the repo root:
    python3 scripts/generate-resume-pdf.py
"""

from pathlib import Path

PAGE_W = 612.0
PAGE_H = 792.0
MARGIN_X = 46.0
CONTENT_W = PAGE_W - 2 * MARGIN_X

# Approximate Helvetica average glyph width factor for clean line wrapping
CHAR_W = 0.50


def pdf_ascii_bytes(text: str) -> bytes:
    """Encode pure ASCII text and escape PDF string delimiters."""
    mapped = (
        text.replace("\u2014", "-")
        .replace("\u2013", "-")
        .replace("\u00b7", "|")
        .replace("\u2022", "-")
        .replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
    )
    raw = mapped.encode("ascii", errors="replace")
    out = bytearray()
    for b in raw:
        if b in (ord("\\"), ord("("), ord(")")):
            out.append(ord("\\"))
        out.append(b)
    return bytes(out)


def approx_text_width(text: str, font_size: float, bold: bool = False) -> float:
    w = 0.0
    factor = 0.56 if bold else 0.53
    for ch in text:
        if ch in "ilI.,;:'|! ":
            w += 0.29 * font_size
        elif ch == "@":
            w += 1.02 * font_size
        elif ch in "mwMW":
            w += 0.84 * font_size
        elif ch.isupper():
            w += 0.67 * font_size
        else:
            w += factor * font_size
    return w


def wrap_text(text: str, font_size: float, max_width: float) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur: list[str] = []
    for word in words:
        cand = " ".join(cur + [word])
        if cur and approx_text_width(cand, font_size) > max_width:
            lines.append(" ".join(cur))
            cur = [word]
        else:
            cur.append(word)
    if cur:
        lines.append(" ".join(cur))
    return lines


class PDFCanvas:
    def __init__(self) -> None:
        self.ops: list[bytes] = []
        self.links: list[tuple[float, float, float, float, str]] = []

    def color_rgb(self, r: float, g: float, b: float) -> None:
        self.ops.append(f"{r:.3f} {g:.3f} {b:.3f} rg".encode("ascii"))

    def stroke_rgb(self, r: float, g: float, b: float) -> None:
        self.ops.append(f"{r:.3f} {g:.3f} {b:.3f} RG".encode("ascii"))

    def line(self, x1: float, y1: float, x2: float, y2: float, width: float = 0.6) -> None:
        self.ops.append(
            f"{width:.2f} w {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S".encode("ascii")
        )

    def rect(self, x: float, y: float, w: float, h: float, rgb: tuple[float, float, float]) -> None:
        self.color_rgb(*rgb)
        self.ops.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re f".encode("ascii"))

    def text(
        self,
        x: float,
        y: float,
        txt: str,
        font: str = "F1",
        size: float = 9.5,
        rgb: tuple[float, float, float] = (0.10, 0.10, 0.10),
    ) -> None:
        self.color_rgb(*rgb)
        encoded = pdf_ascii_bytes(txt)
        self.ops.append(
            b"BT /"
            + font.encode("ascii")
            + f" {size:.2f} Tf 1 0 0 1 {x:.2f} {y:.2f} Tm (".encode("ascii")
            + encoded
            + b") Tj ET"
        )

    def text_right(
        self,
        right_x: float,
        y: float,
        txt: str,
        font: str = "F1",
        size: float = 9.5,
        rgb: tuple[float, float, float] = (0.35, 0.35, 0.35),
    ) -> None:
        w = approx_text_width(txt, size, bold=(font == "F2"))
        self.text(right_x - w, y, txt, font=font, size=size, rgb=rgb)

    def add_link(self, x: float, y: float, w: float, h: float, uri: str) -> None:
        self.links.append((x, y, x + w, y + h, uri))


def build_resume(out_path: Path) -> None:
    c = PDFCanvas()
    dark = (0.06, 0.06, 0.06)
    muted = (0.36, 0.36, 0.36)
    accent = (0.055, 0.486, 0.722)  # #0e7cb8 Metro Cyan

    y = PAGE_H - 46.0

    # Header
    c.text(MARGIN_X, y, "Abhay Sharma", font="F2", size=20.0, rgb=dark)
    y -= 17.0

    loc = "Mohali, Punjab, India"
    sep = "   |   "
    email = "abhaysharma77334@gmail.com"
    gh_label = "github.com/coseye"

    cx = MARGIN_X
    c.text(cx, y, loc, font="F1", size=9.2, rgb=muted)
    cx += approx_text_width(loc, 9.2)
    c.text(cx, y, sep, font="F1", size=9.2, rgb=muted)
    cx += approx_text_width(sep, 9.2)

    ew = approx_text_width(email, 9.2)
    c.text(cx, y, email, font="F1", size=9.2, rgb=accent)
    c.add_link(cx, y - 2.0, ew, 12.0, f"mailto:{email}")
    cx += ew
    c.text(cx, y, sep, font="F1", size=9.2, rgb=muted)
    cx += approx_text_width(sep, 9.2)

    gw = approx_text_width(gh_label, 9.2)
    c.text(cx, y, gh_label, font="F1", size=9.2, rgb=accent)
    c.add_link(cx, y - 2.0, gw, 12.0, "https://github.com/coseye")
    y -= 15.0

    # Availability / Focus
    c.text(
        MARGIN_X,
        y,
        "Research roles & freelance engineering  |  Applied AI, Computer Vision & Embedded Edge Systems",
        font="F3",
        size=9.3,
        rgb=muted,
    )
    y -= 20.0

    def section_heading(title: str) -> None:
        nonlocal y
        c.text(MARGIN_X, y, title, font="F2", size=10.5, rgb=accent)
        y -= 4.5
        c.stroke_rgb(0.82, 0.82, 0.82)
        c.line(MARGIN_X, y, PAGE_W - MARGIN_X, y, width=0.6)
        y -= 14.0

    def draw_bullets(items: list[str], indent: float = 12.0) -> None:
        nonlocal y
        for item in items:
            wrapped = wrap_text(item, 9.2, CONTENT_W - indent - 6.0)
            for idx, line in enumerate(wrapped):
                if idx == 0:
                    c.rect(MARGIN_X + 2.0, y + 2.1, 3.0, 3.0, accent)
                c.text(MARGIN_X + indent, y, line, font="F1", size=9.2, rgb=dark)
                y -= 12.4
            y -= 2.0

    # EXPERIENCE
    section_heading("EXPERIENCE")

    # Role 1
    c.text(MARGIN_X, y, "Medoc Health", font="F2", size=10.0, rgb=dark)
    c.text_right(PAGE_W - MARGIN_X, y, "Apr. 2025 \u2013 Present", font="F1", size=9.2, rgb=muted)
    y -= 12.5
    c.text(
        MARGIN_X,
        y,
        "AI Team Lead  (Promoted from AI & Hardware Intern \u00b7 Tenure since Mar. 2024)",
        font="F3",
        size=9.2,
        rgb=muted,
    )
    c.text_right(PAGE_W - MARGIN_X, y, "Mohali, Punjab", font="F3", size=9.2, rgb=muted)
    y -= 14.0
    draw_bullets(
        [
            "Lead a 5-engineer team (2 testing/benchmarks, 2 modeling, 1 data eval) owning system architecture and evaluation criteria.",
            "Engineered a wearable camera/voice assistant for doctors, migrating from Raspberry Pi Zero 2 to an ESP32-S3 hybrid edge/cloud architecture and cutting latency from ~10s to ~2s.",
            "Built medical scan, lab-diagnostic classification, and prescription digitization (OCR + NLP) pipelines backed by test benchmarks.",
            "Architected dermatology video-to-3D face scanning, progressing from photogrammetry to Gaussian Splatting + virtual-camera remeshing.",
            "Designed a compact two-piece 3D-printed enclosure with sparse thermal scheduling, soldering, and assembly for manufacturing.",
            "In development: leading architecture of an automated attendance system and AI assistance tools for radiology reporting.",
        ]
    )
    y -= 5.0

    # Role 2
    c.text(MARGIN_X, y, "Medoc Health", font="F2", size=10.0, rgb=dark)
    c.text_right(PAGE_W - MARGIN_X, y, "Mar. 2024 \u2013 Apr. 2025", font="F1", size=9.2, rgb=muted)
    y -= 12.5
    c.text(MARGIN_X, y, "AI & Hardware Intern", font="F3", size=9.2, rgb=muted)
    c.text_right(PAGE_W - MARGIN_X, y, "Mohali, Punjab", font="F3", size=9.2, rgb=muted)
    y -= 14.0
    draw_bullets(
        [
            "Designed systematic testing protocols for computer vision pipelines and medical diagnostic reporting workflows.",
            "Bridged software AI models with embedded hardware and sensor peripherals, leading to promotion prior to graduation.",
        ]
    )
    y -= 7.0

    # PROJECTS
    section_heading("SELECTED PROJECTS & RESEARCH")

    c.text(
        MARGIN_X,
        y,
        "Multi-Stage Electromagnetic Coilgun (B.Sc. Physics Thesis)",
        font="F2",
        size=9.8,
        rgb=dark,
    )
    c.text_right(PAGE_W - MARGIN_X, y, "May 2025", font="F1", size=9.2, rgb=muted)
    y -= 13.0
    draw_bullets(
        [
            "Designed and built a multi-stage linear reluctance accelerator with high-voltage capacitive discharge circuitry, optical gate sensing, and sequential stage-timing logic to mitigate suck-back.",
        ]
    )
    y -= 3.0

    c.text(
        MARGIN_X,
        y,
        "Multimodal Screening for Asbestos-Related Pulmonary & Pleural Disease",
        font="F2",
        size=9.8,
        rgb=dark,
    )
    c.text_right(PAGE_W - MARGIN_X, y, "Nov. 2026", font="F1", size=9.2, rgb=muted)
    y -= 13.0
    draw_bullets(
        [
            "Missingness-aware multimodal architecture combining occupational history, symptoms, and chest radiographs with input quality gating, patient-level evaluation splits, and explicit abstention.",
        ]
    )
    y -= 7.0

    # EDUCATION
    section_heading("EDUCATION")

    c.text(MARGIN_X, y, "Chandigarh University", font="F2", size=10.0, rgb=dark)
    c.text_right(PAGE_W - MARGIN_X, y, "Aug. 2021 \u2013 May 2025", font="F1", size=9.2, rgb=muted)
    y -= 12.5
    c.text(MARGIN_X, y, "Bachelor of Science (Honours) in Physics", font="F3", size=9.3, rgb=muted)
    c.text_right(PAGE_W - MARGIN_X, y, "Mohali, Punjab", font="F3", size=9.2, rgb=muted)
    y -= 14.0
    draw_bullets(
        [
            "Core Coursework: Quantum Mechanics, Statistical Physics, Applied Electronics, Calculus, Electromagnetism.",
        ]
    )
    y -= 7.0

    # SKILLS
    section_heading("TECHNICAL SKILLS")

    skill_rows = [
        ("Programming:", "Python, C / C++ (Embedded), SQL, Bash"),
        ("AI & Vision:", "PyTorch, TensorFlow, OpenCV, Scikit-Learn, NLP, OCR, 3D Reconstruction (3DMM)"),
        ("Hardware & Embedded:", "ESP32-S3, Raspberry Pi Zero 2, Circuit Design, Soldering & Assembly, 3D Printing"),
        ("Systems & Workflow:", "Git / GitHub, Linux, Edge AI Optimization, Evaluation Harnesses"),
    ]
    for label, vals in skill_rows:
        c.text(MARGIN_X, y, label, font="F2", size=9.2, rgb=dark)
        c.text(MARGIN_X + 114.0, y, vals, font="F1", size=9.2, rgb=muted)
        y -= 14.0

    assert y >= 32.0, f"PDF overflowed single page (final y={y:.1f})"

    # Assemble raw PDF objects
    stream_bytes = b"\n".join(c.ops) + b"\n"
    objs: list[bytes] = []

    # 1: Catalog, 2: Pages, 3: Page, 4: Contents, 5/6/7: Fonts, 8+: Link Annots
    annot_refs = " ".join(f"{8 + i} 0 R" for i in range(len(c.links)))
    annots_entry = f" /Annots [{annot_refs}]" if c.links else ""

    objs.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
    objs.append(b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n")
    objs.append(
        f"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W:.0f} {PAGE_H:.0f}] "
        f"/Resources << /Font << /F1 5 0 R /F2 6 0 R /F3 7 0 R >> >> "
        f"/Contents 4 0 R{annots_entry} >>\nendobj\n".encode("ascii")
    )
    objs.append(
        f"4 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
        + stream_bytes
        + b"endstream\nendobj\n"
    )
    objs.append(
        b"5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>\nendobj\n"
    )
    objs.append(
        b"6 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>\nendobj\n"
    )
    objs.append(
        b"7 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique /Encoding /WinAnsiEncoding >>\nendobj\n"
    )

    for idx, (x1, y1, x2, y2, uri) in enumerate(c.links):
        obj_id = 8 + idx
        objs.append(
            f"{obj_id} 0 obj\n<< /Type /Annot /Subtype /Link /Rect [{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}] "
            f"/Border [0 0 0] /A << /S /URI /URI ({uri}) >> >>\nendobj\n".encode("ascii")
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    buf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets: list[int] = [0]
    for obj in objs:
        offsets.append(len(buf))
        buf.extend(obj)

    xref_pos = len(buf)
    buf.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        buf.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    buf.extend(
        f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode(
            "ascii"
        )
    )
    out_path.write_bytes(bytes(buf))
    print(f"Generated {out_path} ({len(buf)} bytes, final y={y:.1f})")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    build_resume(root / "public" / "Abhay-Sharma-Resume.pdf")
