# Kap Stories

An AI-assisted production and publishing platform for the **Kap Stories** YouTube channel.

**Content languages: English and Tamil.** The workflow will create localized versions of each approved story, preserving the plot, character identities, and learning objective while adapting wording naturally for each language.

The first release is approval-first: AI-generated scripts, visuals, audio, and metadata must be reviewed before anything is published.

## Initial architecture

- n8n — scheduling and workflow orchestration
- Python / FastAPI — application API
- PostgreSQL — content and workflow metadata
- FFmpeg — final video assembly
- External AI providers — optional script, image, video, and voice generation
- YouTube Data API — future upload and scheduling integration

## Repository layout

```text
backend/             Python API
content/             Content planning conventions and episode briefs
docs/                Architecture, bilingual workflow, and safety notes
docker-compose.yml   Local/server service definition
.env.example         Configuration template (no real credentials)
```

## Getting started

1. Copy `.env.example` to `.env` on the deployment host.
2. Replace every placeholder with unique secrets. Never commit `.env`.
3. Run `docker compose config`, then `docker compose up -d --build`.
4. Check `http://127.0.0.1:8000/health`.
5. Access n8n through an SSH tunnel to the host's loopback-bound port `5678`.

Keep n8n and PostgreSQL private; do not expose them directly to the public internet.

## Publishing principles

- Keep human approval enabled before publishing.
- Create original, age-appropriate stories with meaningful entertainment or educational value.
- Review every language version, video, thumbnail, title, description, voice track, and caption.
- Correctly declare the audience setting in YouTube Studio, including Made for Kids when applicable.
- Avoid repetitive, low-quality, template-spun mass production.
- Add retries, monitoring, and alerts. External service outages can delay releases.

## Current status

Initial scaffold with bilingual English/Tamil channel settings. AI provider integrations, n8n workflows, video rendering, YouTube OAuth, and upload scheduling are not configured yet.
