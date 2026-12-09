import json
import os
from typing import Any

import httpx

SYSTEM_PROMPT = """You are the story development assistant for Kap Stories, a children's storytelling channel.
Create original, age-appropriate, warm, engaging stories. Never use copyrighted characters or imitate a living creator.
Avoid dangerous instructions, frightening content, stereotypes, humiliation, or manipulative messaging.
Return only valid JSON. English and Tamil must be natural, culturally appropriate versions of the same story, not literal translations.
Create original generic characters consistently across scenes. Do not request text, logos, watermarks, or copyrighted characters in images."""


async def generate_story_pack(*, theme: str, age_range: str, learning_goal: str, duration_minutes: int) -> dict[str, Any]:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured on the server.")

    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    requested_shape = {
        "story_title_en": "string",
        "story_title_ta": "string",
        "synopsis_en": "string",
        "synopsis_ta": "string",
        "characters": [{"name": "string", "visual_description": "string"}],
        "scenes": [{
            "scene_number": 1,
            "visual_prompt": "string",
            "narration_en": "string",
            "narration_ta": "string",
            "subtitle_text": {"en": "string", "ta": "string", "hi": "string", "te": "string", "ml": "string", "kn": "string"}
        }],
        "review_flags": ["string"]
    }
    user_prompt = f"""Create a production-ready story pack for Kap Stories.
Theme: {theme}
Target age range: {age_range}
Learning / entertainment goal: {learning_goal}
Target runtime: about {duration_minutes} minutes.

Return a JSON object following this structure:
{json.dumps(requested_shape, ensure_ascii=False)}
Use 5-10 scenes depending on runtime. Each scene needs concise English and Tamil narration with matching meaning. For each scene provide draft subtitle text in all six languages (en, ta, hi, te, ml, kn). These subtitle texts are untimed; do not invent SRT timestamps. Keep names and continuity consistent. Include human review flags. Visual prompts must be child-friendly, consistent, original, and contain no embedded text."""

    payload = {
        "model": model,
        "temperature": 0.7,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ]
    }
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json=payload
        )
        response.raise_for_status()
        data = response.json()

    result = json.loads(data["choices"][0]["message"]["content"])
    required = {"story_title_en", "story_title_ta", "scenes", "review_flags"}
    missing = required.difference(result)
    if missing:
        raise ValueError(f"Model response is missing required fields: {sorted(missing)}")
    if not isinstance(result["scenes"], list) or not result["scenes"]:
        raise ValueError("Model response did not include any scenes.")
    return result
