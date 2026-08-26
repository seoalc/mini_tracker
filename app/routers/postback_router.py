from fastapi import APIRouter, Request, HTTPException

from app.database.click_repository import get_by_click_id
from app.database.conversion_repository import save_conversion, DuplicateConversionError, get_conversions_limit, get_conversions_by_click_id

router = APIRouter()

@router.get("/postback")
async def postback(click_id: str, event_type: str):
    click = get_by_click_id(click_id)

    if not click:
        raise HTTPException(status_code=404, detail="Click not found")

    try:
        save_conversion(click_id=click_id, event_type=event_type)
    except DuplicateConversionError as e:
        raise HTTPException(status_code=409, detail=str(e))

    return {"message": "Postback received and saved", "click_id": click_id, "event_type": event_type}

@router.get("/conversions")
async def conversions(limit: int = 10):
    conversions = get_conversions_limit(limit)
    return {"conversions": conversions}

@router.get("/conversions/{click_id}")
async def get_conversion(click_id: str):
    conversion = get_conversions_by_click_id(click_id)
    if conversion is None:
        raise HTTPException(status_code=404, detail="Conversion not found")
    return {"conversion": conversion}