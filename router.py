def route_claim(data, missing_fields):
    description = (data.get("description") or "").lower()
    estimated_damage = data.get("estimated_damage")

    if missing_fields:
        return "Manual Review", "Mandatory fields are missing."

    
    fraud_keywords = ["fraud", "inconsistent", "staged"]

    for word in fraud_keywords:
        if word in description:
            return "Investigation", "Suspicious keywords detected in description."

    if "injury" in description:
        return "Specialist Queue", "Injury-related claim detected."

    if estimated_damage is not None and estimated_damage < 25000:
        return "Fast-track", "Damage below 25000 threshold."


    return "Standard Processing", "No special routing conditions met."
