from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.models import Event


def get_dashboard_analytics(db: Session):

    total_events = db.query(Event).count()

    login_attempts = (
        db.query(Event)
        .filter(Event.event_type == "LOGIN_ATTEMPT")
        .count()
    )

    failed_logins = (
        db.query(Event)
        .filter(
            Event.event_type == "LOGIN_ATTEMPT",
            Event.status == "FAILED"
        )
        .count()
    )

    successful_logins = (
        db.query(Event)
        .filter(
            Event.event_type == "LOGIN_ATTEMPT",
            Event.status == "SUCCESS"
        )
        .count()
    )

    unique_ips = (
        db.query(Event.ip)
        .distinct()
        .count()
    )

    top_ip = (
        db.query(
            Event.ip,
            func.count(Event.id).label("count")
        )
        .group_by(Event.ip)
        .order_by(func.count(Event.id).desc())
        .first()
    )

    recent_events = (
        db.query(Event)
        .order_by(Event.id.desc())
        .limit(10)
        .all()
    )

    return {

        "total_events": total_events,

        "login_attempts": login_attempts,

        "failed_logins": failed_logins,

        "successful_logins": successful_logins,

        "unique_ips": unique_ips,

        "top_ip": top_ip.ip if top_ip else "-",

        "top_ip_count": top_ip.count if top_ip else 0,

        "recent_events": recent_events

    }