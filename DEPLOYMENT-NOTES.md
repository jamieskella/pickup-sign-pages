# Deployment notes for pick-up-sign.com

## Outstanding: AASA Content-Type (your action — Cloudflare DNS)

`/.well-known/apple-app-site-association` is currently served by GitHub Pages
with `Content-Type: application/octet-stream`. iOS 13+ silently rejects this
and Universal Links break — the file might as well not exist.

GitHub Pages itself cannot override response headers. The fix lives at
Cloudflare (your DNS layer for pick-up-sign.com).

### One-time setup in the Cloudflare dashboard

1. **Cloudflare dashboard** → pick-up-sign.com → **Rules** → **Transform Rules**
   → **Modify Response Header** → **Create rule**.
2. **Rule name:** `AASA Content-Type`
3. **When incoming requests match:**
   - Field: `URI Path`
   - Operator: `equals`
   - Value: `/.well-known/apple-app-site-association`
4. **Then... modify response header:**
   - Operation: `Set static`
   - Header name: `Content-Type`
   - Value: `application/json`
5. **Save and deploy.**

### Verify after deploying the rule

```bash
curl -sI https://pick-up-sign.com/.well-known/apple-app-site-association \
  | grep -i content-type
# Expected: content-type: application/json
```

Once that returns `application/json`, Universal Links work. Until then, app
deep links from Safari, Messages, and Mail will fall back to opening the
website instead of the app.

## Outstanding: nothing else

Everything else in this PR is live the moment GitHub Pages publishes the
merge commit. Run the post-deploy validation script (`PR description → 4.
Post-deploy validation`) on `main` after merge and the discovery surface is
complete.
