// Zero-dependency Node.js 18+ client & CI/CD quality gate for SiteSpec Audit API.
// Usage: RAPIDAPI_KEY=your_key node examples/node_audit.mjs https://example.com 70

const apiKey = process.env.RAPIDAPI_KEY;
const apiHost = process.env.RAPIDAPI_HOST || "sitespec-audit.p.rapidapi.com";
const targetUrl = process.argv[2] || "https://cloudflare.com";
const minScore = Number(process.argv[3] || "70");

if (!apiKey) {
  console.error("Missing RAPIDAPI_KEY. Get a free key at https://rapidapi.com/Fernandoalf06/api/sitespec-audit");
  process.exit(1);
}

const endpoint = `https://${apiHost}/v1/audit/full?url=${encodeURIComponent(targetUrl)}`;
const res = await fetch(endpoint, {
  headers: {
    "X-RapidAPI-Key": apiKey,
    "X-RapidAPI-Host": apiHost
  }
});

if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}

const report = await res.json();
console.log(JSON.stringify({
  final_url: report.final_url,
  overall_score: report.overall_score,
  overall_grade: report.overall_grade,
  scores: report.scores,
  llms_txt_present: report.ai_readiness?.llms_txt?.present ?? false
}, null, 2));

if (Number(report.overall_score) < minScore) {
  console.error(`Audit score ${report.overall_score} is below minimum threshold ${minScore}.`);
  process.exit(2);
}
