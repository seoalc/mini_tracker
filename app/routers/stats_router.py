from fastapi import APIRouter

from app.database.stats_repository import get_total_clicks, get_total_conversions, get_conversions_count_by_event_type

router = APIRouter()

@router.get("/stats")
async def stats():
    total_clicks = get_total_clicks()
    total_conversions = get_total_conversions()
    registration_count = get_conversions_count_by_event_type("registration")
    deposit_count = get_conversions_count_by_event_type("deposit")

    if total_clicks == 0:
        conversion_rate = 0.0
        registration_rate = 0.0
        deposit_rate = 0.0
    else:
        conversion_rate = round((total_conversions / total_clicks) * 100, 2)
        registration_rate = round((registration_count / total_clicks) * 100, 2)
        deposit_rate = round((deposit_count / total_clicks) * 100, 2)

    

    return {
        "total_clicks": total_clicks,
        "total_conversions": total_conversions,
        "conversion_rate": conversion_rate,
        "registrations": registration_count,
        "registration_rate": registration_rate,
        "deposits": deposit_count,
        "deposit_rate": deposit_rate
    }