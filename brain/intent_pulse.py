def update_intent_pulse(current_score, user_input):
    """
    Increases the intent score based on user behavior.
    This simulates how a real sales agent judges interest.
    """

    user_input = user_input.lower()

    if "price" in user_input or "cost" in user_input:
        current_score += 15

    if "pro plan" in user_input or "pro" in user_input:
        current_score += 25

    if "youtube" in user_input or "instagram" in user_input:
        current_score += 20

    if "try" in user_input or "sign up" in user_input:
        current_score += 40

    # Cap score at 100
    return min(current_score, 100)
