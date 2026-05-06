from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from db import (
    init_db,
    save_lead,
    get_lead,
    append_history,
    get_history
)

from extract import (
    extract_details,
    get_model
)

from ai import get_ai_reply

app = FastAPI()




@app.on_event("startup")
def startup_event():

    print("Loading models...")

    get_model()

    print("Models loaded.")


templates = Jinja2Templates(
    directory="templates"
)

init_db()


# --------------------------
# HOME
# --------------------------

@app.get(
    "/",
    response_class=HTMLResponse
)
def home(request: Request):

    return templates.TemplateResponse(
        name="index.html",
        request=request
    )


# --------------------------
# INTENT DETECTION
# --------------------------

def detect_intent(message: str):

    msg = message.lower()

    if any(w in msg for w in [
        "fee",
        "price",
        "cost"
    ]):

        return "pricing"

    if any(w in msg for w in [
        "duration",
        "how long"
    ]):

        return "duration"

    if any(w in msg for w in [
        "placement",
        "job guarantee"
    ]):

        return "placement"

    if any(w in msg for w in [
        "course",
        "career",
        "learn"
    ]):

        return "explore"

    return "general"


# --------------------------
# HUMANIZED RESPONSES
# --------------------------

def greet():

    return (
        "Hi 👋 I’m Aira from ABC Institute. "
        "I’d be happy to help you explore careers, courses, and opportunities. "
        "What are you interested in?"
    )


def pricing_response():

    return (
        "Our programs usually range between ₹25,000 and ₹70,000 depending on the specialization. "
        "What kind of career path are you exploring?"
    )


def duration_response():

    return (
        "Most programs run between 3 to 9 months depending on the course. "
        "What area are you interested in?"
    )


def placement_response():

    return (
        "We provide placement support including projects, interview preparation, "
        "and career guidance. What kind of role are you aiming for?"
    )


# --------------------------
# ADAPTIVE QUESTIONS
# --------------------------

def get_adaptive_questions(lead):

    return [

        (
            "goal",
            "What are you mainly looking for — getting a job, upskilling, or switching careers?"
        ),

        (
            "experience",
            "Do you have any prior experience, or are you just getting started?"
        ),

        (
            "timeline",
            "When are you planning to begin?"
        ),

        (
            "name",
            "By the way, what should I call you?"
        )
    ]


# --------------------------
# CHAT
# --------------------------

@app.get("/chat")
def chat(
    user_id: int,
    phone: str,
    message: str
):

    try:

        message = message.strip()

        msg_lower = message.lower()

        # --------------------------
        # INTENT
        # --------------------------

        intent = detect_intent(message)

        # --------------------------
        # GET OLD LEAD
        # --------------------------

        lead = get_lead(
            user_id,
            phone
        ) or {}

        # --------------------------
        # SPECIAL CASES
        # --------------------------

        if msg_lower in [
            "no",
            "no experience",
            "fresher"
        ]:

            details = {
                "experience": "beginner"
            }

        else:

            details = extract_details(
                message
            )

        # --------------------------
        # MERGE DATA
        # --------------------------

        updated_lead = {
            **lead,
            **details
        }

        # --------------------------
        # SAVE LEAD
        # --------------------------

        save_lead(
            user_id,
            phone,
            **updated_lead
        )

        # --------------------------
        # SAVE USER MESSAGE
        # --------------------------

        append_history(
            phone,
            f"user: {message}"
        )

        # --------------------------
        # LOAD HISTORY
        # --------------------------

        raw_history = get_history(
            phone
        )[-4:]

        history = []

        for item in raw_history:

            if item.startswith("user:"):

                history.append({
                    "role": "user",
                    "content": item.replace(
                        "user:",
                        ""
                    ).strip()
                })

            elif item.startswith(
                "assistant:"
            ):

                history.append({
                    "role": "assistant",
                    "content": item.replace(
                        "assistant:",
                        ""
                    ).strip()
                })

        # --------------------------
        # GREETING
        # --------------------------

        if (
            msg_lower in {
                "hi",
                "hello",
                "hey"
            }
            and len(history) < 2
        ):

            return {
                "reply": greet()
            }

        # --------------------------
        # QUICK RESPONSES
        # --------------------------

        if intent == "pricing":

            return {
                "reply": pricing_response()
            }

        if intent == "duration":

            return {
                "reply": duration_response()
            }

        if intent == "placement":

            return {
                "reply": placement_response()
            }

        # --------------------------
        # ASK MISSING DETAILS
        # --------------------------

        questions = get_adaptive_questions(
            updated_lead
        )

        for field, question in questions:

            if not updated_lead.get(field):

                return {
                    "reply": question
                }

        # --------------------------
        # AI RESPONSE
        # --------------------------

        messages = [

            *history,

            {
                "role": "user",
                "content": f"""
User profile:
{updated_lead}

User message:
{message}

Instructions:
- Have a natural human conversation
- Understand the user's goals first
- Do not immediately recommend courses
- Keep replies short and conversational
- Ask only ONE smart follow-up question
- Sound supportive and intelligent
"""
            }
        ]

        reply = get_ai_reply(
            messages
        )

        # --------------------------
        # SAVE AI MESSAGE
        # --------------------------

        append_history(
            phone,
            f"assistant: {reply}"
        )

        # --------------------------
        # FINAL RESPONSE
        # --------------------------

        return {
            "reply": reply
        }

    except Exception as e:

        print("ERROR:", e)

        return {
            "reply":
            "I’m sorry, something went wrong on my end. Please try again."
        }