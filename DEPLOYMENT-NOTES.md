# Deployment notes for pick-up-sign.com

## Known Content-Type gaps (GitHub Pages constraint)

GitHub Pages serves every extensionless file as `application/octet-stream` and
offers no way to override it. Three files on this site are affected:

- `/.well-known/apple-app-site-association` — should be `application/json` (iOS
  13+ silently rejects octet-stream and Universal Links break)
- `/.well-known/api-catalog` — should be `application/linkset+json` per RFC 9727
- `/.well-known/agent-skills` — should be `application/json`

All three are spec-mandated to live at extensionless canonical paths, so giving
them `.json` extensions isn't a fix — it just breaks discoverability.

Real impact is small for PickUp Sign today: Universal Links aren't a live
priority, and most agents fall back to body sniffing on octet-stream. But it's
worth documenting because the fix is identical to AASA and trivial on Vercel:

```json
{
  "headers": [
    {
      "source": "/.well-known/apple-app-site-association",
      "headers": [{ "key": "Content-Type", "value": "application/json" }]
    },
    {
      "source": "/.well-known/api-catalog",
      "headers": [{ "key": "Content-Type", "value": "application/linkset+json" }]
    },
    {
      "source": "/.well-known/agent-skills",
      "headers": [{ "key": "Content-Type", "value": "application/json" }]
    }
  ]
}
```

Until then, deep links from Safari/Messages/Mail fall back to opening the
website (acceptable), and discovery agents body-sniff the JSON (also acceptable
for every modern client tested).

## Post-deploy validation

After merging this PR, GitHub Pages will rebuild in ~1-2 minutes. Then run:

```bash
for url in \
  "https://pick-up-sign.com/.well-known/gpc.json" \
  "https://pick-up-sign.com/.well-known/tdmrep.json" \
  "https://pick-up-sign.com/.well-known/dnt-policy.txt" \
  "https://pick-up-sign.com/.well-known/ai-plugin.json" \
  "https://pick-up-sign.com/.well-known/agent-skills" \
  "https://pick-up-sign.com/.well-known/api-catalog" \
  "https://pick-up-sign.com/openapi.json" \
  "https://pick-up-sign.com/discovery-manifest.json" \
  "https://pick-up-sign.com/sitemap.xml" ; do
  read code ct < <(curl -s -o /dev/null -w "%{http_code} %{content_type}" -L "$url")
  printf "%-65s  %s  %s\n" "$url" "$code" "$ct"
done
```

Every URL should report `200` and a non-`text/html` Content-Type matching
`/discovery-manifest.json`.
