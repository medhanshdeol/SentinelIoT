from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.services.dashboard_service import get_dashboard_data
from app.devices.camera import camera

from app.database.database import get_db
from app.database.crud import (
    save_event,
    get_event_statistics
)

router = APIRouter(
    prefix="/camera",
    tags=["Camera"]
)

templates = Jinja2Templates(directory="app/templates")

@router.get("/login")
async def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="camera/login.html",
        context={
            "camera": camera,
            "error": None
        }
    )

@router.post("/login")
async def login_submit(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    save_event(
        db=db,
        device="Camera",
        event_type="LOGIN_ATTEMPT",
        ip=request.client.host,
        endpoint=request.url.path,
        method=request.method,
        username=username,
        password=password,
        user_agent=request.headers.get("user-agent"),
        status="FAILED"
    )

    return templates.TemplateResponse(
        request=request,
        name="camera/login.html",
        context={
            "camera": camera,
            "error": "Invalid username or password"
        }
    )

@router.get("/dashboard")
async def dashboard(
    request: Request,
    db: Session = Depends(get_db)
):

    save_event(
        db=db,
        device="Camera",
        event_type="DASHBOARD_VIEW",
        ip=request.client.host,
        endpoint=request.url.path,
        method=request.method,
        user_agent=request.headers.get("user-agent"),
        status="SUCCESS"
    )

    dashboard_data = get_dashboard_data(db)

    dashboard_data["request"] = request
    dashboard_data["active_page"] = "dashboard"

    return templates.TemplateResponse(
        request=request,
        name="dashboard/index.html",
        context=dashboard_data
    )

@router.get("/deviceinfo")
async def device_info(
    request: Request,
    db: Session = Depends(get_db)
):

    save_event(
        db=db,
        device="Camera",
        event_type="DEVICE_INFO_VIEW",
        ip=request.client.host,
        endpoint=request.url.path,
        method=request.method,
        user_agent=request.headers.get("user-agent"),
        status="SUCCESS"
    )

    context = get_dashboard_data(db)
    context.update({"request": request, "active_page": "deviceinfo"})
    return templates.TemplateResponse(request=request, name="camera/deviceinfo.html", context=context)


@router.get("/network")
async def network_page(
    request: Request,
    db: Session = Depends(get_db)
):

    save_event(
        db=db,
        device="Camera",
        event_type="NETWORK_VIEW",
        ip=request.client.host,
        endpoint=request.url.path,
        method=request.method,
        user_agent=request.headers.get("user-agent"),
        status="SUCCESS"
    )

    network = {
        "ip": "192.168.1.101",
        "gateway": "192.168.1.1",
        "dns": "8.8.8.8",
        "subnet": "255.255.255.0",
        "mac": "AC:4D:16:29:88:0A"
    }

    context = get_dashboard_data(db)
    context.update({"request": request, "active_page": "network", "network": network})
    return templates.TemplateResponse(request=request, name="camera/network.html", context=context)


@router.get("/")
async def root():

    return RedirectResponse("/camera/dashboard")
