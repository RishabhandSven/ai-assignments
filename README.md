# HealthFirst Clinic FAQ Chatbot

Repository path: `week1/assignment_1/`

A simple, rule-based Python chatbot for **HealthFirst Clinic** (a multi-specialty outpatient clinic serving 200+ patients/day). Built with the Python standard library only.

## Setup & Usage

Requires Python 3 (no external packages needed).

Run in interactive CLI mode:

```bash
python chatbot.py
```

Run the 15 built-in test cases and save the output log:

```bash
python chatbot.py --test > test_log.txt
```

## Design Decisions

1. **Why keyword matching is used:**
   Keyword matching (`keyword in cleaned`) is fast, deterministic, easy to debug, and requires zero external dependencies or API keys. For a fixed set of clinic FAQs, it gives predictable answers every time.

2. **Why `emergency_contact` is checked first:**
   Safety comes first. If a patient types a message that mentions both an emergency symptom (e.g., `"urgent"`, `"chest pain"`) and a routine request (e.g., `"book a slot"`), checking `emergency_contact` at the top of `INTENTS` guarantees they immediately receive 911/ER instructions instead of a booking link.

3. **Limits of a rule-based bot vs. AI assistants/agents:**
   - **Rule-based bot:** Only understands exact keywords we anticipate, cannot handle typos or complex phrasing reliably, has no memory across turns, and cannot take real actions (like actually booking a slot in a database).
   - **AI assistants/agents:** Understand natural language and context, handle paraphrasing and multi-turn conversations, and can call tools/APIs to look up live schedules or book appointments—at the cost of higher latency, compute/API cost, and less predictable outputs.
