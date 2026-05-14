#!/usr/bin/env python3
"""
nano_banana.py — gera imagens de cada slide do briefing via OpenRouter + Nano Banana.

Uso:
  uv run python3 nano_banana.py \
    --briefing cache/briefings/2026-04-23-checklist-carro-usado.json \
    --out cache/renders/2026-04-23-checklist-carro-usado/ \
    [--model google/gemini-3-pro-image-preview] \
    [--slides 1,10]  # opcional: só regera slides específicos

Requer: OPENROUTER_API_KEY no env.
Custo aprox: $0.04-0.10 por slide. 10 slides ≈ $0.40-$1.00.
"""
import argparse
import base64
import json
import os
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError


MODEL_DEFAULT = "google/gemini-2.5-flash-image"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def call_openrouter(prompt: str, model: str, api_key: str, retries: int = 2) -> bytes:
    """Call OpenRouter with image generation modality. Returns PNG bytes."""
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "modalities": ["image", "text"],
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://grupox5.com.br",
        "X-Title": "X5 Carrossel Auto",
    }
    data = json.dumps(body).encode("utf-8")

    last_err = None
    for attempt in range(retries + 1):
        try:
            req = Request(OPENROUTER_URL, data=data, headers=headers, method="POST")
            with urlopen(req, timeout=180) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if "error" in payload:
                raise RuntimeError(f"OpenRouter error: {payload['error']}")
            msg = payload["choices"][0]["message"]
            imgs = msg.get("images") or []
            if not imgs:
                raise RuntimeError(f"No images returned. content={str(msg.get('content'))[:200]}")
            url = imgs[0].get("image_url", {}).get("url", "") if isinstance(imgs[0], dict) else ""
            if not url.startswith("data:"):
                raise RuntimeError(f"Unexpected image url format: {url[:80]}")
            b64 = url.split("base64,", 1)[1]
            usage = payload.get("usage", {})
            cost = usage.get("cost", 0)
            return base64.b64decode(b64), cost
        except (HTTPError, RuntimeError) as e:
            last_err = e
            if attempt < retries:
                wait = 2 ** attempt
                print(f"  retry {attempt+1}/{retries} in {wait}s (err: {e})", file=sys.stderr)
                time.sleep(wait)
            else:
                raise


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--briefing", required=True, help="Path to briefing JSON")
    p.add_argument("--out", required=True, help="Output directory")
    p.add_argument("--model", default=MODEL_DEFAULT, help=f"OpenRouter model (default: {MODEL_DEFAULT})")
    p.add_argument("--slides", default="", help="Comma-separated slide numbers to (re)generate, e.g. '1,10'. Default: all")
    args = p.parse_args()

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        print("❌ OPENROUTER_API_KEY not set. Update /root/.claude/settings.json and restart shell.", file=sys.stderr)
        sys.exit(1)

    briefing = json.loads(Path(args.briefing).read_text(encoding="utf-8"))
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    slides_filter = None
    if args.slides:
        slides_filter = {int(n) for n in args.slides.split(",")}

    total_cost = 0.0
    successes = 0
    failures = []

    print(f"→ Briefing: {args.briefing}")
    print(f"→ Modelo: {args.model}")
    print(f"→ Output: {out_dir}")
    print(f"→ Slides: {len(briefing.get('slides', []))}")
    print("")

    for slide in briefing.get("slides", []):
        n = slide.get("n")
        if slides_filter and n not in slides_filter:
            continue
        prompt = slide.get("prompt_imagem", "").strip()
        if not prompt:
            print(f"[slide {n}] ⚠ sem prompt_imagem, pulando")
            continue

        out_path = out_dir / f"slide{n}.png"
        print(f"[slide {n}] → {out_path.name} ...", flush=True)
        t0 = time.time()
        try:
            png_bytes, cost = call_openrouter(prompt, args.model, api_key)
            out_path.write_bytes(png_bytes)
            total_cost += cost
            successes += 1
            dt = time.time() - t0
            print(f"  ✓ {len(png_bytes)//1024} KB · ${cost:.4f} · {dt:.1f}s")
        except Exception as e:
            failures.append((n, str(e)))
            print(f"  ✗ FALHOU: {e}")

    # Manifest for downstream tools
    manifest = {
        "briefing": str(Path(args.briefing).resolve()),
        "model": args.model,
        "total_cost_usd": round(total_cost, 4),
        "successes": successes,
        "failures": failures,
        "out_dir": str(out_dir.resolve()),
        "slides": [
            {"n": s.get("n"), "png": str((out_dir / f"slide{s.get('n')}.png").resolve())}
            for s in briefing.get("slides", [])
            if (out_dir / f"slide{s.get('n')}.png").exists()
        ],
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2))

    print("")
    print(f"✓ {successes} imagens geradas | ✗ {len(failures)} falhas | total ${total_cost:.4f}")
    print(f"✓ Manifest: {out_dir}/manifest.json")
    if failures:
        sys.exit(2)


if __name__ == "__main__":
    main()
