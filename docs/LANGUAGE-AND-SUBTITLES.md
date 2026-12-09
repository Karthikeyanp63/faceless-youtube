# Kap Stories — Language and subtitle workflow

## Channel language plan

Kap Stories will support both English and Tamil.

The initial production approach is to create a separate English version and Tamil version of each selected story. Each version should have narration and matching subtitles in its own language. This avoids forcing two languages into one narration track and gives viewers a clear language choice.

## Localization rules

- Start from one approved story brief and story outline.
- Write natural English and natural Tamil scripts; do not rely on literal word-for-word translation.
- Preserve character names, plot, moral, safety meaning, and scene continuity across versions.
- Adapt idioms, jokes, and cultural references so they sound natural in each language.
- Use separate reviewed narration tracks for English and Tamil.
- Generate subtitle files with accurate timing for each narration track.
- Human-review Tamil spelling, grammar, punctuation, names, and subtitle timing before approval.

## Multiple subtitle tracks

The subtitle pipeline must support multiple selectable language tracks rather than permanently burning one language into every video.

Initial required subtitle tracks:
- English (en)
- Tamil (ta)

Additional subtitle languages can be enabled later through channel configuration without changing the story-generation design.

Preferred subtitle deliverables:
- SRT for broad editing and upload compatibility.
- WebVTT for web-player and workflow use.

For every release, validate:
- Subtitle language matches the selected audio track.
- No missing or duplicated lines.
- Reading speed and line length are appropriate for children.
- Timing is synchronized with speech.
- Names and key story terms remain consistent.
- Captions do not cover important visual action or text.

## Publishing model

Initially publish separate English and Tamil video versions, with their corresponding subtitle tracks. Keep a human approval gate for scripts, voice tracks, final renders, thumbnails, metadata, audience designation, and subtitle files.

Do not enable unattended publishing until the complete bilingual pipeline has been tested.
