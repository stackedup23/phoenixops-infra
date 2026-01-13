def score_output(text: str):
    score = {
        "syntax_integrity": 0.9,
        "style_consistency": 0.9,
        "risk_of_regression": 0.1
    }

    if "TODO" in text or "FIXME" in text:
        score["risk_of_regression"] += 0.2

    if len(text.strip()) < 50:
        score["syntax_integrity"] -= 0.2

    return score
