from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy import desc

from app.database.models import Event


def save_event(
    db: Session,
    device: str,
    event_type: str,
    ip: str = None,
    endpoint: str = None,
    method: str = None,
    username: str = None,
    password: str = None,
    user_agent: str = None,
    status: str = None,
):

    event = Event(

        device=device,

        event_type=event_type,

        ip=ip,

        endpoint=endpoint,

        method=method,

        username=username,

        password=password,

        user_agent=user_agent,

        status=status

    )

    db.add(event)

    db.commit()

    db.refresh(event)

    return event


def get_all_events(
    db: Session
):

    return (

        db.query(Event)

        .order_by(desc(Event.timestamp))

        .all()

    )


def get_recent_events(
    db: Session,
    limit: int = 10
):

    return (

        db.query(Event)

        .order_by(desc(Event.timestamp))

        .limit(limit)

        .all()

    )


def get_event_statistics(
    db: Session
):

    total_events = (

        db.query(Event)

        .count()

    )

    login_attempts = (

        db.query(Event)

        .filter(
            Event.event_type == "LOGIN_ATTEMPT"
        )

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

    recent_events = get_recent_events(db)

    return {

        "total_events": total_events,

        "login_attempts": login_attempts,

        "failed_logins": failed_logins,

        "successful_logins": successful_logins,

        "unique_ips": unique_ips,

        "recent_events": recent_events

    }


def get_top_ips(
    db: Session,
    limit: int = 5
):

    return (

        db.query(

            Event.ip,

            func.count(Event.id).label("count")

        )

        .group_by(Event.ip)

        .order_by(

            func.count(Event.id).desc()

        )

        .limit(limit)

        .all()

    )


def get_device_statistics(
    db: Session
):

    return (

        db.query(

            Event.device,

            func.count(Event.id).label("count")

        )

        .group_by(Event.device)

        .all()

    )


def get_event_type_statistics(
    db: Session
):

    return (

        db.query(

            Event.event_type,

            func.count(Event.id).label("count")

        )

        .group_by(Event.event_type)

        .all()

    )


def get_attack_timeline(
    db: Session,
    limit: int = 20
):

    events = (

        db.query(Event)

        .order_by(desc(Event.timestamp))

        .limit(limit)

        .all()

    )

    events.reverse()

    return [

        {

            "time": event.timestamp.strftime("%H:%M:%S"),

            "type": event.event_type,

            "status": event.status

        }

        for event in events

    ]


def search_events(
    db: Session,
    keyword: str
):

    return (

        db.query(Event)

        .filter(

            Event.ip.contains(keyword)

            |

            Event.device.contains(keyword)

            |

            Event.event_type.contains(keyword)

            |

            Event.username.contains(keyword)

        )

        .order_by(desc(Event.timestamp))

        .all()

    )



def clear_events(
    db: Session
):

    db.query(Event).delete()

    db.commit()



def get_today_events(
    db: Session
):

    from datetime import datetime

    today = datetime.utcnow().date()

    return (

        db.query(Event)

        .filter(

            func.date(Event.timestamp) == today

        )

        .count()

    )