from sqlalchemy.orm import Session

from app.database.crud import (
    get_all_events,
    get_event_statistics,
    get_top_ips,
)


def get_event_dashboard(db: Session):

    events = get_all_events(db)

    stats = get_event_statistics(db)

    return {

        "events": events,

        "stats": stats,

        "top_ips": get_top_ips(db)

    }
