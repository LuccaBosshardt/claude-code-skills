#!/usr/bin/env bash
# research_trends.sh — roda Apify (IG + TikTok + YouTube) para mercado automotivo BR
# e salva resultado normalizado em ../cache/trending_YYYY-MM-DD.json
#
# Uso: bash scripts/research_trends.sh [--caps 20,25,15]
# Requer: APIFY_API_TOKEN no env

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CACHE_DIR="$SKILL_DIR/cache"
mkdir -p "$CACHE_DIR"

if [ -z "${APIFY_API_TOKEN:-}" ]; then
  echo "[x5-carrossel-auto] ❌ APIFY_API_TOKEN não setado no ambiente." >&2
  exit 1
fi

DATE=$(date +%F)
TMP=$(mktemp -d)
echo "[x5-carrossel-auto] Pesquisando trending em $TMP"

# Caps padrão (podem ser sobrescritos via --caps IG,TT,YT)
IG_CAP=20
TT_CAP=25
YT_CAP=15

if [ "${1:-}" = "--caps" ] && [ -n "${2:-}" ]; then
  IFS=',' read -r IG_CAP TT_CAP YT_CAP <<< "$2"
fi

# Instagram hashtag scraper
curl -s -X POST "https://api.apify.com/v2/acts/apify~instagram-hashtag-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN&timeout=180" \
  -H "Content-Type: application/json" \
  -d "{
    \"hashtags\": [\"carrosusados\",\"seminovos\",\"compradecarro\",\"revendadecarros\",\"automotivobr\"],
    \"resultsLimit\": $IG_CAP
  }" > "$TMP/ig.json" &
IG_PID=$!

# TikTok free scraper
curl -s -X POST "https://api.apify.com/v2/acts/clockworks~free-tiktok-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN&timeout=180" \
  -H "Content-Type: application/json" \
  -d "{
    \"hashtags\": [\"carrosusados\",\"compracarro\",\"dicasdecarros\",\"automotivobrasil\",\"seminovos\"],
    \"resultsPerPage\": $TT_CAP,
    \"shouldDownloadVideos\": false,
    \"shouldDownloadCovers\": false
  }" > "$TMP/tt.json" &
TT_PID=$!

# YouTube scraper
curl -s -X POST "https://api.apify.com/v2/acts/streamers~youtube-scraper/run-sync-get-dataset-items?token=$APIFY_API_TOKEN&timeout=180" \
  -H "Content-Type: application/json" \
  -d "{
    \"searchKeywords\": \"dicas comprar carro usado 2026\",
    \"maxResults\": $YT_CAP,
    \"maxResultsShorts\": 5,
    \"maxResultStreams\": 0
  }" > "$TMP/yt.json" &
YT_PID=$!

echo "[x5-carrossel-auto] PIDs IG=$IG_PID TT=$TT_PID YT=$YT_PID — aguardando..."
wait $IG_PID; wait $TT_PID; wait $YT_PID

# Normalização
OUT="$CACHE_DIR/trending_$DATE.json"
uv run python3 - "$TMP" "$OUT" <<'PY'
import json, sys
from collections import Counter
from pathlib import Path

tmp = Path(sys.argv[1])
out = Path(sys.argv[2])

def safe_load(p):
    try:
        d = json.load(open(p))
        return d if isinstance(d, list) else []
    except Exception:
        return []

ig = safe_load(tmp/'ig.json')
tt = safe_load(tmp/'tt.json')
yt = safe_load(tmp/'yt.json')

NOISE = ['funk','brazilianfunk','phonk','mcs ','empurra','edit','djnk','🔊','dance','baile']

def is_noise(txt, tags):
    s = f"{txt} {tags}".lower()
    return any(k in s for k in NOISE)

items = []
for p in ig:
    txt = p.get('caption') or ''
    tags = ' '.join(p.get('hashtags') or [])
    items.append({
        'rede':'instagram','tipo':p.get('type','post'),
        'autor':'@'+p.get('ownerUsername',''),
        'conteudo':txt[:400],
        'likes':p.get('likesCount',0) or 0,
        'comentarios':p.get('commentsCount',0) or 0,
        'views':0,
        'url':p.get('url',''),
        'hashtags':p.get('hashtags',[]) or [],
        'data':p.get('timestamp',''),
        'noise': is_noise(txt, tags),
    })
for p in tt:
    txt = p.get('text') or ''
    tags = ' '.join([h.get('name','') for h in (p.get('hashtags') or [])])
    items.append({
        'rede':'tiktok','tipo':'video',
        'autor':'@'+(p.get('authorMeta') or {}).get('name',''),
        'conteudo':txt[:400],
        'likes':p.get('diggCount',0) or 0,
        'comentarios':p.get('commentCount',0) or 0,
        'views':p.get('playCount',0) or 0,
        'url':p.get('webVideoUrl',''),
        'hashtags':[h.get('name','') for h in (p.get('hashtags') or [])],
        'data':p.get('createTimeISO',''),
        'noise': is_noise(txt, tags),
    })
for p in yt:
    txt = p.get('title') or ''
    items.append({
        'rede':'youtube','tipo':p.get('type','video'),
        'autor':'@'+p.get('channelName',''),
        'conteudo':txt[:200],
        'likes':p.get('likes',0) or 0,
        'comentarios':p.get('commentsCount',0) or 0,
        'views':p.get('viewCount',0) or 0,
        'url':p.get('url',''),
        'hashtags':p.get('hashtags',[]) or [],
        'data':p.get('date',''),
        'noise': is_noise(txt, ''),
    })

for i in items:
    i['score'] = i['likes']*1 + i['comentarios']*3 + i['views']*0.05

items.sort(key=lambda x:-x['score'])
market = [i for i in items if not i['noise']]

all_tags = []
for i in market:
    for h in i['hashtags']:
        if h: all_tags.append(h.lower().replace('#',''))

data = {
    'data_coleta': out.name.replace('trending_','').replace('.json',''),
    'total_coletado': len(items),
    'mercado': len(market),
    'top_posts': market[:30],
    'top_hashtags': Counter(all_tags).most_common(30),
}
out.write_text(json.dumps(data, ensure_ascii=False, indent=2))
print(f"[x5-carrossel-auto] ✓ {out} ({len(market)} posts mercado, {len(items)-len(market)} ruído filtrado)")
PY

rm -rf "$TMP"
echo "[x5-carrossel-auto] ✓ Cache pronto: $OUT"
