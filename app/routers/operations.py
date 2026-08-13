from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database.crud import get_attack_timeline, get_event_type_statistics, get_top_ips
from app.database.database import get_db
from app.services.analytics_services import get_dashboard_analytics
from app.services.threat_engine import calculate_threat

router = APIRouter(tags=["Operations"])
templates = Jinja2Templates(directory="app/templates")


def analytics_payload(db: Session) -> dict:
    timeline = get_attack_timeline(db)
    return {
        "summary": get_dashboard_analytics(db),
        "timeline": {
            "labels": [item["time"] for item in timeline],
            "values": [1 for _ in timeline],
        },
        "event_types": {
            "labels": [row.event_type for row in get_event_type_statistics(db)],
            "values": [row.count for row in get_event_type_statistics(db)],
        },
        "top_ips": [
            {"ip": row.ip or "Unknown", "count": row.count}
            for row in get_top_ips(db)
        ],
    }


@router.get("/analytics")
async def analytics_page(request: Request, db: Session = Depends(get_db)):
    payload = analytics_payload(db)
    return templates.TemplateResponse(
        request=request,
        name="operations/analytics.html",
        context={"request": request, "active_page": "analytics", **payload},
    )


@router.get("/analytics/data")
async def analytics_data(db: Session = Depends(get_db)):
    return analytics_payload(db)


@router.get("/ai")
async def ai_page(request: Request, db: Session = Depends(get_db)):
    summary = get_dashboard_analytics(db)
    return templates.TemplateResponse(
        request=request,
        name="operations/ai.html",
        context={
            "request": request,
            "active_page": "ai",
            "stats": summary,
            "ai": calculate_threat(summary),
        },
    )


@router.get("/settings")
async def settings_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        request=request,
        name="operations/settings.html",
        context={"request": request, "active_page": "settings", "summary": get_dashboard_analytics(db)},
    )
