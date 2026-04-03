from __future__ import annotations

from typing import Any

from .config import ANALYSIS_DIMENSIONS, INTAKE_FIELDS, RECOMMENDATION_RULES, REPORT_SECTIONS


def _score_text(text: str) -> int:
    normalized = text.strip()
    if not normalized:
        return 25
    score = 30 + (len(normalized.split()) * 3)
    if any(character.isdigit() for character in normalized):
        score += 5
    return min(score, 100)


def analyze_submission(payload: dict[str, str]) -> dict[str, Any]:
    normalized = {
        field["name"]: str(payload.get(field["name"], "")).strip()
        for field in INTAKE_FIELDS
    }
    dimension_scores = {}
    for index, dimension in enumerate(ANALYSIS_DIMENSIONS):
        field_name = INTAKE_FIELDS[index % len(INTAKE_FIELDS)]["name"]
        dimension_scores[dimension] = _score_text(normalized.get(field_name, ""))

    recommendations = []
    for rule in RECOMMENDATION_RULES:
        lowered = rule.lower()
        if "clarity" in lowered and dimension_scores.get("clarity", 100) < 60:
            recommendations.append(rule)
        elif "urgency" in lowered and dimension_scores.get("urgency", 100) < 60:
            recommendations.append(rule)
        elif "monetization" in lowered and dimension_scores.get("monetization", 100) < 60:
            recommendations.append(rule)

    if not recommendations:
        recommendations.append(
            "The submission is healthy overall. Monitor the top-risk dimension weekly."
        )

    overall_score = round(sum(dimension_scores.values()) / max(len(dimension_scores), 1), 2)
    return {
        "overall_score": overall_score,
        "scores": dimension_scores,
        "recommendations": recommendations[:5],
        "report_sections": REPORT_SECTIONS,
    }
