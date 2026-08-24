from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import RedirectResponse
from app.services.routing_service import offer_destination_url
from app.services.request_service import client_info
from app.database.click_repository import save_click, get_clicks_limit, get_by_click_id

router = APIRouter()

@router.get("/click")
async def click(request: Request, offer: int):
    click_id, destination_url = offer_destination_url(offer)

    client_data = client_info(request)
    save_click(click_id=click_id, offer_id=offer, ip_address=client_data["ip_address"], user_agent=client_data["user_agent"], referer=client_data["referer"])
    # return {"message": "Click registered", "offer": offer, "destination_url": destination_url, **client_data}

    return RedirectResponse(url=destination_url, status_code=302)

@router.get("/landing")
async def landing(click_id: str, offer: int):
    return {"message": "Landing page", "click_id": click_id, "offer": offer}

@router.get("/clicks")
async def list_clicks(limit: int = 10):
    clicks = get_clicks_limit(limit)
    return {"clicks": clicks}

@router.get("/clicks/{click_id}")
async def get_click(click_id: str):
    click = get_by_click_id(click_id)
    if click is None:
        raise HTTPException(status_code=404, detail="Click not found")
    return {"click": click}