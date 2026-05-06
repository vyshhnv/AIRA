
def _course_catalog():
   
    return {
        "data_science": {
            "name": "Data Science & AI Engineering",
            "tags": ["technical", "advanced", "ml", "ai"],
            "level": "advanced"
        },
        "python_fullstack": {
            "name": "Python Full Stack Development",
            "tags": ["technical", "beginner", "web"],
            "level": "beginner"
        },
        "gen_ai": {
            "name": "Generative AI & LLM Engineering",
            "tags": ["technical", "advanced", "ai"],
            "level": "advanced"
        },
        "cloud_devops": {
            "name": "Cloud Computing & DevOps (AWS)",
            "tags": ["technical", "advanced", "cloud"],
            "level": "advanced"
        },
        "cyber_security": {
            "name": "Cyber Security & Ethical Hacking",
            "tags": ["technical", "intermediate", "security"],
            "level": "intermediate"
        },
        "flutter": {
            "name": "Mobile App Development (Flutter)",
            "tags": ["technical", "beginner", "mobile"],
            "level": "beginner"
        },
        "mern": {
            "name": "Web Development (MERN Stack)",
            "tags": ["technical", "beginner", "web"],
            "level": "beginner"
        },
        "digital_marketing": {
            "name": "Digital Marketing",
            "tags": ["commerce", "arts", "beginner", "marketing"],
            "level": "beginner"
        },
        "business_analytics": {
            "name": "Business Analytics",
            "tags": ["commerce", "technical", "analytics"],
            "level": "beginner"
        },
        "qa_testing": {
            "name": "Software Testing & QA",
            "tags": ["technical", "beginner", "testing"],
            "level": "beginner"
        },
        "uiux": {
            "name": "UI/UX Design",
            "tags": ["arts", "creative", "beginner"],
            "level": "beginner"
        }
    }


def score_courses(lead: dict):
    """
    lead = {
      background, goal, experience, timeline
    }
    """

    catalog = _course_catalog()
    scores = {}

    for key, course in catalog.items():
        score = 0

        # --------------------------
        # BACKGROUND MATCH
        # --------------------------
        if lead.get("background") in course["tags"]:
            score += 3

        # --------------------------
        # GOAL MATCH
        # --------------------------
        if lead.get("goal") == "job":
            if "technical" in course["tags"]:
                score += 2

        if lead.get("goal") == "career switch":
            if course["level"] == "beginner":
                score += 2

        # --------------------------
        # EXPERIENCE MATCH
        # --------------------------
        if lead.get("experience") == "beginner":
            if course["level"] == "beginner":
                score += 3

        # --------------------------
        # TIMELINE BOOST
        # --------------------------
        if lead.get("timeline") == "immediate":
            score += 1

        scores[key] = score

    # sort top 2
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    top = ranked[:2]

    results = [
        {
            "key": k,
            "name": catalog[k]["name"],
            "score": s
        }
        for k, s in top
    ]

    return results