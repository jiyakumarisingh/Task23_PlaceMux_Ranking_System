def explain_match(row) -> str:
    """
    Generate a plain-English explanation for a ranking result.
    """

    matched = row.get("matched_skills", [])
    missing = row.get("missing_skills", [])

    score = row.get("match_score", 0)
    skill_score = row.get("skill_match_score", 0)
    experience_match = row.get("experience_match", 0)

    reasons = []

    if matched:
        skill_names = ", ".join(
            skill.replace("_", " ").title()
            for skill in matched
        )

        reasons.append(
            f"Matched skills: {skill_names}"
        )

    reasons.append(
        f"Skill match is {skill_score:.1f}%"
    )

    if experience_match >= 1:
        reasons.append(
            "Experience requirement is satisfied"
        )
    else:
        reasons.append(
            f"Experience match is {experience_match * 100:.1f}%"
        )

    if missing:
        missing_names = ", ".join(
            skill.replace("_", " ").title()
            for skill in missing
        )

        reasons.append(
            f"Missing skills: {missing_names}"
        )

    return (
        f"Match score: {score:.1f}/100. "
        + ". ".join(reasons)
        + "."
    )