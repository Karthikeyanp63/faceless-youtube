# Kap Stories

An AI-assisted production platform for the **Kap Stories** children's storytelling YouTube channel.

## Languages

- Narration versions: English and Tamil.
- Selectable subtitle drafts: English, Tamil, Hindi, Telugu, Malayalam, and Kannada.
- All language versions require human review before release.

## Architecture

- n8n — weekly scheduling and workflow orchestration.
- Python / FastAPI — planning and bilingual story-generation API.
- PostgreSQL — provisioned for future content/workflow persistence.
- FFmpeg — motion-comic rendering from approved still illustrations, narration, and subtitle tracks.
- External AI providers — story generation is API-ready; image generation and text-to-speech adapters remain future work.
- YouTube Data API — upload/scheduling integration remains future work.

## Weekly target

Three long videos and four Shorts. The weekly n8n workflow creates a planning slate; it does not claim to have generated or published videos.

## Run

1. Copy `.env.example` to `.env` and set strong unique secrets.
2. Set `OPENAI_API_KEY` in the server-side `.env` to enable story generation. Never commit secrets.
3. Run `docker compose config`.
4. Run `docker compose up -d --build`.
5. Check `http://127.0.0.1:8000/health`.
6. Import both workflows from `n8n/workflows/` into n8n. Test them before activating the weekly planning workflow.

n8n and the API bind to localhost; access them through an SSH tunnel. Do not expose PostgreSQL or n8n directly to the public internet.

## API

- `GET /health` — health check.
- `POST /pipeline/weekly-plan` — creates a 3-long / 4-Short weekly planning slate.
- `POST /stories/generate` — generates English and Tamil story drafts, scene visual prompts, and untimed subtitle text in six languages.

Example story-generation request:

```json
{
  "theme": "A little elephant learns to share",
  "age_range": "5-8 years",
  "learning_goal": "Kindness and sharing",
  "duration_minutes": 5
}
```

## Motion-comic renderer

The FFmpeg renderer applies gentle pan/zoom movement to approved still images, combines narration, and muxes optional selectable subtitle tracks. See [docs/RENDERING.md](docs/RENDERING.md) and the sample manifest. This is not full character animation or AI text-to-video.

## Release safety

Keep human approval enabled for scripts, translations, visuals, audio, subtitles, final renders, thumbnails, metadata, and audience designation. Correctly designate Made for Kids when applicable. Automatic YouTube publishing is not enabled.

## Current limitations

Story generation requires a server-side OpenAI API key and incurs API usage charges. Image generation, text-to-speech, subtitle alignment, automated rendering triggers, persistent episode storage, notifications, YouTube OAuth, and upload scheduling are not yet implemented.
