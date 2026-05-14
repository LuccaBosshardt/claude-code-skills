#!/usr/bin/env python3
"""
build_preview.py — monta o HTML auto-contido de preview/edição/download.

Lê briefing.json + PNGs gerados (via nano_banana.py), inline base64 as imagens
e substitui placeholders no template carousel_preview.html.

Uso:
  uv run python3 build_preview.py \
    --briefing cache/briefings/2026-04-23-checklist-carro-usado.json \
    --renders cache/renders/2026-04-23-checklist-carro-usado/ \
    --out /root/ip-dashboard/public/pesquisas/x5-carrossel-<slug>-<data>/

Produz:
  <out>/index.html        — self-contained, compartilhável
  <out>/briefing.json     — cópia do briefing usado
"""
import argparse
import base64
import json
import shutil
from pathlib import Path


def read_image_as_datauri(path: Path) -> str:
    if not path.exists():
        return ""
    b = path.read_bytes()
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    b64 = base64.b64encode(b).decode()
    return f"data:{mime};base64,{b64}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--briefing", required=True)
    p.add_argument("--renders", required=True, help="Directory with slide1.png..slide10.png")
    p.add_argument("--out", required=True, help="Output directory (will be created)")
    p.add_argument("--template", default=None, help="Path to template HTML (defaults to ../templates/carousel_preview.html)")
    args = p.parse_args()

    script_dir = Path(__file__).resolve().parent
    template_path = Path(args.template) if args.template else (script_dir.parent / "templates" / "carousel_preview.html")
    template_html = template_path.read_text(encoding="utf-8")

    briefing = json.loads(Path(args.briefing).read_text(encoding="utf-8"))
    renders_dir = Path(args.renders)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Inline slide images as data URIs keyed by slide number
    slide_images = {}
    for slide in briefing.get("slides", []):
        n = slide.get("n")
        png_path = renders_dir / f"slide{n}.png"
        slide_images[str(n)] = read_image_as_datauri(png_path)

    # Load X5 logo as data URI (used inside every slide's badge)
    logo_path = Path("/root/x5-photo-editor/credentials/logo_x5.png")
    x5_logo_uri = read_image_as_datauri(logo_path) if logo_path.exists() else ""

    # Merge render manifest info (cost, model) into briefing if present
    manifest_path = renders_dir / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        briefing["total_cost_usd"] = manifest.get("total_cost_usd", 0)
        briefing["model"] = manifest.get("model", "google/gemini-2.5-flash-image")

    # Replace placeholders
    title = briefing.get("tema", "Carrossel X5")
    date = briefing.get("data_criacao", "")

    html = template_html
    html = html.replace("__TEMA__", title)
    html = html.replace("__DATA__", date)
    html = html.replace("__SLIDE_IMAGES_JSON__", json.dumps(slide_images))
    html = html.replace("__BRIEFING_JSON__", json.dumps(briefing, ensure_ascii=False))
    # Inject X5 logo as a JS constant so renderSlide can use it
    html = html.replace(
        "const SLIDE_IMAGES = ",
        f"const X5_LOGO = {json.dumps(x5_logo_uri)};\nconst SLIDE_IMAGES = ",
    )

    out_html = out_dir / "index.html"
    out_html.write_text(html, encoding="utf-8")

    # Also copy briefing for reference
    (out_dir / "briefing.json").write_text(json.dumps(briefing, ensure_ascii=False, indent=2))

    size_kb = out_html.stat().st_size // 1024
    print(f"✓ {out_html} ({size_kb} KB)")
    print(f"✓ {len(slide_images)} imagens inline")
    if manifest_path.exists():
        print(f"✓ Manifest mesclado · modelo: {briefing.get('model')} · custo: ${briefing.get('total_cost_usd',0)}")


if __name__ == "__main__":
    main()
