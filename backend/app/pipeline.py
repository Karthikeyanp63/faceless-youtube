from datetime import date, timedelta


def create_weekly_plan(week_start: date | None = None) -> dict:
    """Create a production slate; this does not fabricate completed videos."""
    start = week_start or date.today()
    long_days = [0, 2, 4]  # Monday, Wednesday, Friday
    short_days = [1, 3, 5, 6]  # Tuesday, Thursday, Saturday, Sunday
    slots = []

    for index, offset in enumerate(long_days, start=1):
        slots.append({
            "slot_id": f"long-{index}",
            "format": "long",
            "planned_date": (start + timedelta(days=offset)).isoformat(),
            "status": "idea_pending",
            "requires_human_approval": True
        })

    for index, offset in enumerate(short_days, start=1):
        slots.append({
            "slot_id": f"short-{index}",
            "format": "short",
            "planned_date": (start + timedelta(days=offset)).isoformat(),
            "status": "idea_pending",
            "requires_human_approval": True
        })

    return {
        "channel": "Kap Stories",
        "week_start": start.isoformat(),
        "timezone": "Asia/Kolkata",
        "targets": {"long_videos": 3, "shorts": 4},
        "status": "planning_only",
        "slots": slots,
        "note": "This creates a planning slate only. Story generation, rendering, review, and publishing are separate steps."
    }
