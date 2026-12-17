def emergency_score(level):

    scores = {
        "Low": 25,
        "Medium": 60,
        "High": 90
    }

    return scores.get(level,0)


def generate_outreach_message(
    blood_group,
    hospital,
    location,
    units
):

    return f"""
🚨 URGENT BLOOD REQUIRED 🚨

Blood Group: {blood_group}

Units Needed: {units}

Hospital: {hospital}

Location: {location}

Verified by LifeLink AI

Please share this story and help save a life.
"""