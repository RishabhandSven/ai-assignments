"""HealthFirst Clinic rule-based FAQ chatbot."""

import sys

INTENTS = {
    "emergency_contact": {
        "keywords": [
            "emergency",
            "urgent",
            "911",
            "ambulance",
            "chest pain",
            "bleeding",
            "unconscious",
            "trouble breathing",
            "heart attack",
            "stroke",
        ],
        "reply": (
            "EMERGENCY: Please call 911 immediately or go to the nearest ER. "
            "For urgent clinic triage, call our 24/7 emergency line at (555) 911-0199."
        ),
    },
    "appointment_booking": {
        "keywords": [
            "appointment",
            "book",
            "schedule",
            "visit",
            "reschedule",
            "cancel",
            "slot",
        ],
        "reply": (
            "To book, reschedule, or cancel an appointment at HealthFirst Clinic, "
            "call (555) 234-5678 or visit healthfirstclinic.example/book."
        ),
    },
    "doctor_availability": {
        "keywords": [
            "doctor",
            "specialist",
            "available",
            "availability",
            "cardiologist",
            "pediatrician",
            "dermatologist",
            "physician",
        ],
        "reply": (
            "Our primary care doctors and specialists (Cardiology, Pediatrics, "
            "Dermatology, Orthopedics) are available Mon-Sat. Call (555) 234-5678 "
            "for same-day openings."
        ),
    },
    "clinic_hours": {
        "keywords": [
            "hours",
            "open",
            "close",
            "closing",
            "timing",
            "weekend",
            "sunday",
            "saturday",
        ],
        "reply": (
            "HealthFirst Clinic is open Mon-Fri 8:00 AM - 7:00 PM and Saturday "
            "9:00 AM - 4:00 PM. We are closed on Sundays."
        ),
    },
    "insurance_accepted": {
        "keywords": [
            "insurance",
            "coverage",
            "covered",
            "medicare",
            "medicaid",
            "aetna",
            "blue cross",
            "cigna",
            "united",
        ],
        "reply": (
            "We accept most major plans including Blue Cross, Aetna, Cigna, "
            "UnitedHealthcare, Medicare, and Medicaid. Bring your insurance card "
            "to your visit."
        ),
    },
    "test_reports": {
        "keywords": [
            "test",
            "report",
            "results",
            "lab",
            "blood work",
            "x-ray",
            "xray",
            "scan",
        ],
        "reply": (
            "Lab and imaging results are usually ready within 24-48 hours. "
            "View them in the patient portal at healthfirstclinic.example/portal "
            "or call (555) 234-5690."
        ),
    },
}

GREETING_KEYWORDS = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]
GREETING_REPLY = (
    "Hello! Welcome to HealthFirst Clinic. I can help with emergencies, "
    "appointments, doctor availability, clinic hours, insurance, and test reports."
)

FALLBACK_REPLY = (
    "I'm sorry, I didn't quite understand that. I can help with emergencies, "
    "appointments, doctor availability, clinic hours, insurance, and test reports. "
    "You can also call our front desk at (555) 234-5678."
)

TEST_INPUTS = [
    "I have severe chest pain, what should I do?",
    "Is this an emergency? My dad is unconscious!",
    "How do I book an appointment for tomorrow?",
    "Can I reschedule my Tuesday visit?",
    "Is a cardiologist available this week?",
    "Which doctors are in today?",
    "What are your clinic hours?",
    "Are you open on Sunday?",
    "Do you accept Blue Cross insurance?",
    "Is Medicare covered at HealthFirst?",
    "Where can I get my blood work test results?",
    "Are my X-ray lab reports ready?",
    "I need urgent ambulance help and also want to book a slot",
    "Hello, can you help me?",
    "What is the weather like today?",
]


def match_intent(user_text):
    """Return (intent_name, reply) for the first matching intent."""
    cleaned = user_text.strip().lower()
    for intent_name, data in INTENTS.items():
        for keyword in data["keywords"]:
            if keyword in cleaned:
                return intent_name, data["reply"]

    for greeting in GREETING_KEYWORDS:
        if greeting in cleaned.split():
            return "greeting", GREETING_REPLY

    return "fallback", FALLBACK_REPLY


def run_tests():
    """Run all 15 sample inputs and print input, matched intent, and reply."""
    for i, query in enumerate(TEST_INPUTS, start=1):
        intent, reply = match_intent(query)
        print(f"[{i:02d}] Input : {query}")
        print(f"     Intent: {intent}")
        print(f"     Reply : {reply}")
        print()


def run_cli():
    """Run an interactive command-line chat loop."""
    print("Welcome to HealthFirst Clinic Assistant! Type 'quit' or 'exit' to stop.")
    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye! Stay healthy.")
            break

        if not user_text:
            continue
        if user_text.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye! Call (555) 234-5678 anytime if you need help.")
            break

        _, reply = match_intent(user_text)
        print(f"Bot: {reply}")


if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        run_cli()
