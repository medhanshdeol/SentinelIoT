from datetime import datetime


def calculate_threat(analytics: dict):

    score = 0
    reasons = []
    recommendations = []

    total_events = analytics.get("total_events", 0)
    failed_logins = analytics.get("failed_logins", 0)
    login_attempts = analytics.get("login_attempts", 0)
    unique_ips = analytics.get("unique_ips", 0)


    if failed_logins >= 10:
        score += 20
        reasons.append("High number of failed login attempts.")
        recommendations.append("Enable account lockout.")

    if failed_logins >= 25:
        score += 20
        reasons.append("Possible brute-force attack detected.")
        recommendations.append("Block offending IP addresses.")

    if unique_ips >= 5:
        score += 15
        reasons.append("Multiple unique IP addresses observed.")

    if unique_ips >= 15:
        score += 20
        reasons.append("Distributed attack behaviour detected.")


    if total_events >= 100:
        score += 15
        reasons.append("High security event volume.")

    if total_events >= 500:
        score += 20
        reasons.append("Abnormal activity spike.")

    if login_attempts > 0:

        failure_ratio = failed_logins / login_attempts

        if failure_ratio >= 0.80:
            score += 20
            reasons.append("Very high login failure ratio.")
            recommendations.append("Enable rate limiting.")

    else:
        failure_ratio = 0


    score = min(score, 100)


    if score <= 20:
        level = "LOW"
        color = "#64F26D"

    elif score <= 50:
        level = "MEDIUM"
        color = "#FFC857"

    elif score <= 80:
        level = "HIGH"
        color = "#FF8A00"

    else:
        level = "CRITICAL"
        color = "#FF4040"

    if not reasons:
        reasons.append("No suspicious behaviour detected.")

    if not recommendations:
        recommendations.append("Continue monitoring the environment.")

    return {

        "score": score,

        "level": level,

        "color": color,

        "reasons": reasons,

        "recommendations": recommendations,

        "generated_at": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),

        "failure_ratio": round(failure_ratio * 100, 2)

    }