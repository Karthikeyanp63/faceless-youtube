# Motion-comic rendering

The first render mode uses approved AI-generated still illustrations with gentle pan/zoom movement (Ken Burns effect), narration audio, and optional selectable subtitle tracks. This is a practical first animation style for a CPU-only server; it is not full character animation or AI text-to-video.

## Episode folder

Create an episode directory under the mounted `/workspace/storage` volume:

```text
episode-0001/
  manifest.json
  images/
  audio/
  subtitles/
  renders/
```

Copy `docs/examples/render-manifest.example.json` to the episode as `manifest.json`, then add approved assets and update paths/durations.

## Render

Inside the API container:

```bash
docker compose exec api python -m app.renderer /workspace/storage/episode-0001/manifest.json
```

Supported formats: `landscape` (1920x1080) and `portrait` (1080x1920). Subtitle tracks are muxed as selectable MP4 text tracks when provided. Subtitle timestamps must already be aligned to the final narration audio.

## Important

- Use only original or properly licensed images, voices, sound effects, and music.
- Human-review every image and audio track before rendering.
- The renderer does not generate images, voices, or timed subtitles. Those assets must be produced and reviewed by their respective stages.
- Rendering is CPU-intensive. The Instabox server has no detected GPU, so keep scene counts and resolution sensible and render during off-peak hours.
