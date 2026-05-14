#!/usr/bin/env bash
# research_viral_carousels.sh — coleta carrosséis virais de revendas premium pra referência de design
# Input: nenhum (usa hashtags hardcoded — editar aqui pra outros nichos)
# Output: cache/carrosseis_virais_YYYY-MM-DD.json
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CACHE_DIR="$SKILL_DIR/cache"
mkdir -p "$CACHE_DIR"

if [ -z "${APIFY_API_TOKEN:-}" ]; then
  echo "[x5-pesquisa-apify] ❌ APIFY_API_TOKEN não setado" >&2
  exit 1
fi

DATE=$(date +%F)
TMP=$(mktemp -d)

echo "[x5-pesquisa-apify] Buscando carrosséis virais premium..."

curl -s -X POST "https://api.apify.com/v2/acts/apify~instagram-hashtag-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN&timeout=240" \
  -H "Content-Type: application/json" \
  -d '{
    "hashtags": [
      "carrospremium","seminovospremium","bmwusado","porscheusado","audiusado",
      "mercedesusado","rangeroverusado","revendapremium","carroselinstagram"
    ],
    "resultsLimit": 40
  }' > "$TMP/ig.json"

OUT="$CACHE_DIR/carrosseis_virais_$DATE.json"

uv run python3 - "$TMP" "$OUT" <<'PY'
import json, sys, base64, urllib.request
from pathlib import Path

tmp, out = Path(sys.argv[1]), Path(sys.argv[2])
posts = json.load(open(tmp/"ig.json"))
if not isinstance(posts, list): posts = []

def fetch_b64(url, max_bytes=400_000):
    """Fetch image URL and encode base64. Cap at 400KB."""
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = r.read(max_bytes)
        return f"data:image/jpeg;base64,{base64.b64encode(data).decode()}"
    except Exception:
        return ""

carrosseis = []
for p in posts:
    if p.get("type") != "Sidecar":  # "Sidecar" = carrossel no IG
        continue
    carrosseis.append({
        "autor": "@" + (p.get("ownerUsername") or ""),
        "caption_hook": (p.get("caption") or "")[:200],
        "n_slides": len(p.get("childPosts") or []) + 1,
        "likes": p.get("likesCount", 0) or 0,
        "comments": p.get("commentsCount", 0) or 0,
        "url": p.get("url", ""),
        "cover_url": p.get("displayUrl", ""),
        "cover_b64": fetch_b64(p.get("displayUrl", "")),
        "hashtags": p.get("hashtags", []) or [],
        "timestamp": p.get("timestamp", ""),
    })

# Rank por engajamento
carrosseis.sort(key=lambda c: -(c["likes"] + c["comments"]*3))
top = carrosseis[:20]  # só top 20 pra controlar tamanho do cache

data = {
    "data_coleta": out.name.replace("carrosseis_virais_","").replace(".json",""),
    "total_coletado": len(posts),
    "tipo_carousel": len(carrosseis),
    "top_carrosseis": top,
    "hint_para_claude": "Olhe os cover_b64 e classifique o layout visual. Layouts possíveis: magazine-cover, split-60-40, polaroid-stack, zine-typographic, photo-fullbleed, data-heavy, before-after."
}
out.write_text(json.dumps(data, ensure_ascii=False, indent=2))
print(f"[x5-pesquisa-apify] ✓ {out} ({len(top)} carrosséis top / {len(carrosseis)} carousels / {len(posts)} posts total)")
PY

rm -rf "$TMP"
