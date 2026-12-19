<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Daniel Almeida — AI Systems Engineer · Deterministic RAG · Local-First MIR · Self-Hosted Infra" src="assets/hero-dark.svg" width="100%">
  </picture>
</div>

I build **deterministic, testable systems around retrieval, analysis and automation** — and the self-hosted infrastructure to run them. Measurable behaviour over demos: unit tests, reproducible pipelines, documented architecture.

[**danielalmeida.org**](https://danielalmeida.org) · [**nexoratecnologia.com**](https://nexoratecnologia.com) · [**sumula.ai**](https://sumula.ai)

---

## Flagship Lab

<table>
<tr>
<td width="50%" valign="top">

### [music-ai](https://github.com/srdanielalmeida/music-ai)
**Local-first Music Information Retrieval lab.**<br>
Extracts verifiable descriptors (tempo, key, chords, structure) with confidence scores and turns them into copyright-safe Suno prompts.<br><br>
`Python 3.12` `Demucs` `librosa` `PyTorch`<br>
**Status:** v2 pipeline · 13 CPU-only unit tests · CI green

</td>
<td width="50%" valign="top">

### [geoai](https://github.com/srdanielalmeida/geoai)
**Deterministic Generative Engine Optimization audit.**<br>
Scores how citable a text is for LLM answer engines (PAWC, claims density, 60-word RAG block) — no LLM in the loop. Based on KDD 2024.<br><br>
`Python` `CLI` `FastAPI`<br>
**Status:** v0.1.0 · 15 offline tests · CI green · package release pending

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [sumula-backend](https://github.com/srdanielalmeida/sumula-backend)
**Backend of sumula.ai** — a Knowledge Management & Second Brain platform powered by RAG, vector embeddings, and semantic graphs.<br>
Async ingestion API storing items and graph nodes as 3072-d embeddings in PostgreSQL/pgvector.<br><br>
`FastAPI` `SQLAlchemy (async)` `pgvector` `Gemini embeddings`<br>
**Status:** ingestion layer · retrieval in progress

</td>
<td width="50%" valign="top">

### [nexora-n8n-blueprints](https://github.com/srdanielalmeida/nexora-n8n-blueprints)
**Blueprints for autonomous B2B agents** on n8n: WhatsApp SDR qualification, calendar scheduling, lead enrichment.<br>
Catalog with Mermaid flow designs and a CI sanitization gate for every workflow file.<br><br>
`n8n` `OpenAI` `Webhooks`<br>
**Status:** catalog + specs · workflow JSON being published

</td>
</tr>
</table>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/architecture-light.svg">
    <img alt="Ecosystem map: music-ai, geoai + nexora-geo-worker, sumula-backend + prototipo-sumula, nexora-n8n-blueprints, on a self-hosted Docker/Coolify surface" src="assets/architecture-dark.svg" width="100%">
  </picture>
</div>

## Ecosystem & Infrastructure

- [**nexora-geo-worker**](https://github.com/srdanielalmeida/nexora-geo-worker) — Cloudflare Worker serving `llms.txt`, `robots.txt`, `/.well-known/ai.txt` and AI summary/FAQ JSON at the edge, proxying everything else to the origin.
- [**prototipo-sumula**](https://github.com/srdanielalmeida/prototipo-sumula) — static UX prototype of the sumula.ai second-brain experience (onboarding, graph, generate, marketplace screens).
- [**danielalmeida.org**](https://github.com/srdanielalmeida/danielalmeida.org) — Next.js 16 + Supabase site with an article/newsletter admin; deployed with Coolify.

**Stack in production use:** `Python` · `TypeScript` · `Node.js` · `FastAPI` · `PyTorch` · `PostgreSQL/pgvector` · `Cloudflare Workers` · `n8n` · `Docker` · `Coolify` · `Traefik`

## Open Source Activity

<!-- OSS:START -->
| Repository | Latest release | Stars | Last push |
|---|---|---:|---|
| [music-ai](https://github.com/srdanielalmeida/music-ai) | [v0.2.0](https://github.com/srdanielalmeida/music-ai/releases/tag/v0.2.0) | 0 | 2026-12-19 |
| [geoai](https://github.com/srdanielalmeida/geoai) | — | 0 | 2026-12-19 |
| [sumula-backend](https://github.com/srdanielalmeida/sumula-backend) | — | 0 | 2026-12-19 |
| [prototipo-sumula](https://github.com/srdanielalmeida/prototipo-sumula) | — | 0 | 2026-12-19 |
| [nexora-n8n-blueprints](https://github.com/srdanielalmeida/nexora-n8n-blueprints) | — | 0 | 2026-12-19 |
| [nexora-geo-worker](https://github.com/srdanielalmeida/nexora-geo-worker) | — | 0 | 2026-12-19 |
| [danielalmeida.org](https://github.com/srdanielalmeida/danielalmeida.org) | — | 0 | 2026-12-19 |
<!-- OSS:END -->

<sub>Table refreshed daily by [a workflow](.github/workflows/update-profile.yml) using only the GitHub REST API and the built-in `GITHUB_TOKEN`.</sub>

## Connect

Open to collaboration on retrieval systems, GEO / answer-engine tooling, MCP servers and self-hosted infrastructure.
Reach me through [danielalmeida.org](https://danielalmeida.org) or [Nexora Tecnologia](https://nexoratecnologia.com).
