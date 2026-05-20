# Deployment notes for pick-up-sign.com

## AASA — not applicable for this site

The skill flags GitHub Pages serving `/.well-known/apple-app-site-association`
as `application/octet-stream` (which iOS 13+ silently rejects). On Vercel-hosted
Skella projects, this is fixed with a `_headers` file or `vercel.json` header
override.

This site is GitHub Pages without a proxy in front, and the AASA file is shipped
mostly for completeness — Universal Links aren't a live priority for PickUp Sign.
If/when the site moves to Vercel, the fix is one entry in `vercel.json`:

```json
{
  "headers": [
    {
      "source": "/.well-known/apple-app-site-association",
      "headers": [{ "key": "Content-Type", "value": "application/json" }]
    }
  ]
}
```

Until then, deep links from Safari/Messages/Mail fall back to opening the
website, which is acceptable.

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
