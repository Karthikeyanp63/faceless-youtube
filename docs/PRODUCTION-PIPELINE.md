# Kap Stories production pipeline

## Weekly target

The planning target is three long-form videos and four Shorts per week. This is a target, not a guarantee. Keep a content buffer and alert a human when a provider, render, or upload fails.

## Pipeline stages

1. **Weekly planning** — n8n creates a slate of seven production slots every Monday at 09:00 Asia/Kolkata.
2. **Story brief** — a human selects a slot and supplies theme, intended age range, learning/entertainment goal, and runtime.
3. **Story pack generation** — the backend calls the configured language model to produce English and Tamil story versions, scene breakdown, consistent character descriptions, visual prompts, and draft subtitle text in English, Tamil, Hindi, Telugu, Malayalam, and Kannada.
4. **Editorial review** — a human reviews story quality, language, age suitability, originality, and safety.
5. **Asset creation** — approved visual prompts are used to create original illustrations; English and Tamil narration is generated with a separately configured TTS provider. Image/video and TTS provider adapters are not implemented yet.
6. **Subtitle timing** — create timed SRT files against the final audio using speech alignment or manual timing. Story generation creates untimed subtitle text only.
7. **Motion-comic rendering** — the FFmpeg renderer applies gentle pan/zoom movement to approved still illustrations, adds narration, and muxes optional selectable subtitle tracks. It is a first animation style, not full character animation or generative text-to-video.
8. **Final review** — a human watches the complete render and checks audio, visuals, captions, thumbnail, title, description, and audience designation.
9. **Publish** — YouTube OAuth and upload/scheduling integration are future work. Automatic publishing remains disabled.

## Language design

- Narration: English and Tamil initially.
- Subtitle drafts: English, Tamil, Hindi, Telugu, Malayalam, Kannada.
- Native-language review is required for all six languages; machine translation alone is insufficient for a children's channel.
- Subtitle timing must be generated against final narration audio; do not use estimated timestamps.

## API

- GET /health — service health.
- POST /pipeline/weekly-plan — returns a seven-slot planning slate.
- POST /stories/generate — generates a bilingual story pack and six-language untimed subtitle text when OPENAI_API_KEY is configured.

## Rendering

See RENDERING.md and docs/examples/render-manifest.example.json. The API container installs FFmpeg and mounts the host storage folder at /workspace/storage. The renderer can be run with:

```bash
docker compose exec api python -m app.renderer /workspace/storage/episode-0001/manifest.json
```

## Not yet implemented

Database persistence, image-generation provider adapters, TTS adapters, speech alignment, automated render triggering, thumbnail generation, notifications, YouTube OAuth, and upload scheduling.
