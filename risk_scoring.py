def calculate_risk_score(
    malicious,
    suspicious,
    abuse_score
):

    score = (
        malicious * 10
        + suspicious * 5
        + abuse_score * 0.5
    )

    if score > 100:
        score = 100

    return round(score, 2)


def classify_risk(score):

    if score >= 75:
        return "High"

    elif score >= 40:
        return "Medium"

    return "Low"