from fastapi import APIRouter

from app.database.stats_repository import get_total_clicks, get_total_conversions

router = APIRouter()

@router.get("/stats")
async def stats():
    total_clicks = get_total_clicks()
    total_conversions = get_total_conversions()
    return {"total_clicks": total_clicks, "total_conversions": total_conversions}