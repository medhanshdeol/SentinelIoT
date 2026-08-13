from sqlalchemy.orm import Session

from app.devices.camera import camera
from app.services.analytics_services import get_dashboard_analytics
from app.services.threat_engine import calculate_threat


def get_dashboard_data(db: Session) -> dict:
    """Build one live dashboard snapshot from the simulated device and event store."""
    stats = get_dashboard_analytics(db)

    return {
        "camera": camera.get_device_info(),
        "status": camera.get_status(),
        "stats": stats,
        "ai": calculate_threat(stats),
    }
