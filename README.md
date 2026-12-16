<p align="center">
  <img src="assets/sitespec-logo-500x500.png" alt="SiteSpec Audit API Logo" width="110" height="110" />
</p>

<h1 align="center">SiteSpec Audit API — Client Examples, CI Gate &amp; n8n Workflow</h1>

<p align="center">
  <strong>Edge-native, SSRF-hardened REST diagnostics for HTTP security headers, technical SEO &amp; JSON-LD metadata, and AI crawler / <code>llms.txt</code> readiness.</strong>
</p>

<p align="center">
  <a href="https://rapidapi.com/Fernandoalf06/api/sitespec-audit"><strong>Get Free API Key on RapidAPI</strong></a> •
  <a href="https://sitespec-audit-api.cllgfernando04.workers.dev/">Live Docs</a> •
  <a href="openapi/openapi-rapidapi-3.0.3.json">OpenAPI 3.0.3 Spec</a>
</p>

---

## Why SiteSpec Audit API?

Running headless Chromium in CI/CD or n8n just to check HTTP security headers, Schema.org JSON-LD, or `/llms.txt` is slow, memory-heavy, and fragile. **SiteSpec Audit API** runs deterministically on the Cloudflare global edge:

- **Zero headless browser overhead:** Sub-second JSON diagnostics with predictable scoring (`0–100` and letter grades `A+`–`F`).
- **SSRF-hardened by design:** Blocks `localhost`, private IPv4/IPv6 ranges, cloud metadata endpoints, obfuscated numeric IPs, and redirect hops to internal networks (`422` response).
- **AI-Era Ready:** Inspects `robots.txt` policies for `GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `Anthropic-AI`, `PerplexityBot`, `Google-Extended`, and `CCBot`, plus `/llms.txt` markdown structure.

---

## Endpoints

| Endpoint | Purpose |
| :--- | :--- |
| `GET /v1/health` | Service health & version check |
| `GET /v1/audit/security?url=...` | Scores HSTS, CSP, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy, COOP/CORP, HTTPS, and server header leaks |
| `GET /v1/audit/meta?url=...` | Extracts `<title>`, meta description, canonical, viewport, OpenGraph, Twitter Cards, headings (`h1`–`h3`), missing `alt` counts, links, and JSON-LD `@type` arrays |
| `GET /v1/audit/ai-ready?url=...` | Parses `robots.txt` AI crawler permissions and validates `/llms.txt` markdown presence & links |
| `GET /v1/audit/full?url=...` | Weighted composite audit combining all three modules with severity-sorted `findings` (`critical`, `warning`, `info`) |

---

## Real Output Sample (`GET /v1/audit/full?url=https://stripe.com`)

```json
{
  "target_url": "https://stripe.com",
  "final_url": "https://stripe.com/en-sg",
  "http_status": 200,
  "overall_score": 92,
  "overall_grade": "A",
  "scores": {
    "security": 85,
    "meta": 93,
    "ai_readiness": 100
  },
  "security": {
    "grade": "A",
    "https_enforced": true
  },
  "meta": {
    "title": "Stripe | Financial Infrastructure to Grow Your Revenue",
    "json_ld": {
      "count": 1,
      "types": ["WebSite", "Organization"]
    }
  },
  "ai_readiness": {
    "llms_txt": {
      "present": true
    }
  },
  "findings": [
    {
      "severity": "warning",
      "category": "security",
      "code": "MISSING_PERMISSIONS_POLICY",
      "message": "Missing security header 'permissions-policy'.",
      "recommendation": "Add 'permissions-policy: camera=(), microphone=(), geolocation=()'."
    }
  ]
}
```

---

## Quickstarts

### 1. cURL
Verify the `X-RapidAPI-Host` header shown in your [RapidAPI Hub playground](https://rapidapi.com/Fernandoalf06/api/sitespec-audit):
```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
bash examples/curl_audit.sh https://cloudflare.com
```

### 2. Python (Zero Dependencies — stdlib only)
```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
python3 examples/python_audit.py https://cloudflare.com
```

### 3. Node.js 18+ (Zero Dependencies — CI/CD Gate)
Fails with exit code `2` if `overall_score` drops below `70`:
```bash
RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY" node examples/node_audit.mjs https://cloudflare.com 70
```

### 4. GitHub Actions Workflow
Copy [`examples/github-action-site-audit.yml`](examples/github-action-site-audit.yml) into `.github/workflows/site-audit.yml` and add `RAPIDAPI_KEY` to repository secrets.

### 5. n8n Workflow Template
Import [`examples/n8n-sitespec-audit-workflow.json`](examples/n8n-sitespec-audit-workflow.json) directly into n8n (`Workflow -> Import from File`), replace `YOUR_RAPIDAPI_KEY` in the **SiteSpec Full Audit** node, and connect Slack/Discord/Email on the `true` branch of **Score Below 70?**.

---

## Pricing (RapidAPI Hub)
- **BASIC:** `$0 / month` — 150 requests/month (`5 req/min`)
- **PRO:** `$9 / month` — 5,000 requests/month (`30 req/min`)
- **ULTRA:** `$29 / month` — 25,000 requests/month (`120 req/min`)

[Subscribe on RapidAPI Hub →](https://rapidapi.com/Fernandoalf06/api/sitespec-audit)
---

## Ecosystem: White-Label Agency Kit & Free Local CLI

Want to run local zero-dependency audits offline or deliver branded client PDF reports?
- **Free MIT Local CLI:** [SiteSpec Audit Lite](https://github.com/Fernandoalf06/sitespec-audit-lite)
- **Pro Agency Automation Kit ($29, early-bird $19 with code EARLYAGENCY):** [SiteSpec Agency Audit Automation Kit on Gumroad](https://sitespecstudio.gumroad.com/l/sitespec-agency-audit-kit) — includes White-Label Executive HTML/PDF Report Generator, 3 importable n8n workflows, Make.com blueprint, GitHub Actions gate, obots.txt/llms.txt & security header presets, and agency delivery playbook.
