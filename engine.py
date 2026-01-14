from brain.intent_pulse import update_intent_pulse
from brain.memory import ConversationMemory
from tools.lead_capture import mock_lead_capture

memory = ConversationMemory()

def process_message(user_input):
    # Update intent score
    memory.intent_score = update_intent_pulse(
        memory.intent_score,
        user_input
    )

    # If user is not yet high intent
    if memory.intent_score < 70:
        return f"I'm happy to help 😊 (Interest Level: {memory.intent_score}%)"

    # High intent detected → start lead capture
    if memory.name is None:
        return "Looks like you're interested! What's your name?"

    if memory.email is None:
        return "Thanks! Could you please share your email?"

    if memory.platform is None:
        return "Which platform do you create content on?"

    # All details collected → capture lead
    mock_lead_capture(memory.name, memory.email, memory.platform)
    return "🎉 You're all set! Our team will contact you soon."
