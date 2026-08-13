import csv
import io

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request

from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse, StreamingResponse

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.services.event_service import get_event_dashboard
from app.database.crud import clear_events, get_all_events

router = APIRouter(
    prefix="/events",
    tags=["Attack Logs"]
)

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get("/")
async def events_page(
    request: Request,
    db: Session = Depends(get_db)
):

    data = get_event_dashboard(db)

    data["request"] = request
    data["active_page"] = "events"

    return templates.TemplateResponse(
        request=request,
        name="events/index.html",
        context=data
    )


@router.get("/export")
async def export_events(db: Session = Depends(get_db)):
    """Download the captured event metadata as a CSV file."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["timestamp", "device", "event_type", "ip", "endpoint", "method", "username", "status"])
    for event in get_all_events(db):
        writer.writerow([
            event.timestamp.isoformat() if event.timestamp else "",
            event.device,
            event.event_type,
            event.ip,
            event.endpoint,
            event.method,
            event.username,
            event.status,
        ])

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=sentineliot-events.csv"},
    )


@router.post("/clear")
async def delete_events(db: Session = Depends(get_db)):
    clear_events(db)
    return RedirectResponse(url="/events/", status_code=303)
