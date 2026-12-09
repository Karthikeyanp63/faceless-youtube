from datetime import date
import os

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.pipeline import create_weekly_plan
from app.story_generator import generate_story_pack

app = FastAPI(
    title="Kap Stories API",
    description="Production planning and bilingual story-generation services for Kap Stories.",
    version="0.2.0",
)


class WeeklyPlanRequest(BaseModel):
    week_start: date | None = None


class StoryRequest(BaseModel):
    theme: str = Field(min_length=3, max_length=160)
    age_range: str = Field(default="5-8 years", min_length=3, max_length=40)
    learning_goal: str = Field(min_length=3, max_length=240)
    duration_minutes: int = Field(default=5, ge=2, le=15)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "kap-stories-api"}


@app.get("/", tags=["operations"])
def root() -> dict[str, str]:
    return {
        "name": "Kap Stories",
        "status": "scaffold",
        "message": "Planning and bilingual story generation endpoints are available; media and publishing integrations are pending."
    }


@app.post("/pipeline/weekly-plan", tags=["production"])
def weekly_plan(request: WeeklyPlanRequest | None = None) -> dict:
    """Create the weekly 3-long / 4-Short planning slate. Does not publish content."""
    return create_weekly_plan(request.week_start if request else None)


@app.post("/stories/generate", tags=["production"])
async def generate_story(request: StoryRequest) -> dict:
    """Generate English/Tamil narration and untimed subtitle drafts in six languages."""
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(
            status_code=503,
            detail="Story generation is not configured. Set OPENAI_API_KEY on the server."
        )
    try:
        story = await generate_story_pack(
            theme=request.theme,
            age_range=request.age_range,
            learning_goal=request.learning_goal,
            duration_minutes=request.duration_minutes,
        )
        return {
            "channel": "Kap Stories",
            "status": "draft_pending_human_review",
            "narration_languages": ["en", "ta"],
            "subtitle_languages": ["en", "ta", "hi", "te", "ml", "kn"],
            "subtitle_timing": "not_generated",
            "story": story,
            "publishing_enabled": False,
        }
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=502, detail="The configured AI provider returned an error.") from exc
    except (ValueError, KeyError, TypeError) as exc:
        raise HTTPException(status_code=502, detail=f"Could not validate the generated story pack: {exc}") from exc
