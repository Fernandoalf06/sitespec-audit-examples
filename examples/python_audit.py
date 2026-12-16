"""Zero-dependency Python 3 client for SiteSpec Audit API via RapidAPI."""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request


def audit_site(
    target_url: str,
    endpoint: str = "full",
    *,
    rapidapi_key: str | None = None,
    rapidapi_host: str | None = None,
) -> dict:
    """Calls SiteSpec Audit API and returns the parsed JSON diagnostic report."""
    key = (rapidapi_key or os.getenv("RAPIDAPI_KEY", "")).strip()
    if not key:
        raise RuntimeError(
            "Missing RAPIDAPI_KEY environment variable. "
            "Subscribe at https://rapidapi.com/Fernandoalf06/api/sitespec-audit"
        )
    host = (rapidapi_host or os.getenv("RAPIDAPI_HOST", "sitespec-audit.p.rapidapi.com")).strip()
    query = urllib.parse.urlencode({"url": target_url})
    url = f"https://{host}/v1/audit/{endpoint}?{query}"

    req = urllib.request.Request(
        url,
        headers={
            "X-RapidAPI-Key": key,
            "X-RapidAPI-Host": host,
            "Accept": "application/json",
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "https://cloudflare.com"
    report = audit_site(target, endpoint="full")
    print(f"Target: {report.get('final_url')}")
    print(f"Overall Score: {report.get('overall_score')} ({report.get('overall_grade')})")
    print("Breakdown:", json.dumps(report.get("scores", {}), indent=2))

    ai_bots = ((report.get("ai_readiness") or {}).get("robots_txt") or {}).get("crawlers", {})
    print("AI Crawlers:", json.dumps(ai_bots, indent=2))

    findings = report.get("findings") or []
    print(f"Top Findings ({len(findings)} total):")
    for item in findings[:5]:
        print(f"  - [{item['severity'].upper()}] {item['code']}: {item['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
