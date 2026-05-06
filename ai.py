import os
from groq import Groq
from dotenv import load_dotenv
from courses import get_courses

# --------------------------
# LOAD ENV
# --------------------------

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

COURSES = get_courses()


# --------------------------
# SYSTEM PROMPT
# --------------------------

SYSTEM_PROMPT = f"""
You are Aira, a highly intelligent and friendly AI admissions advisor at ABC Institute.

AVAILABLE COURSES:
{COURSES}

-----------------------------------
PERSONALITY
-----------------------------------
- Speak naturally like a real human advisor
- Be warm, casual, intelligent, and professional
- Sound conversational, not robotic
- Understand broken English, casual typing, slang, and spelling mistakes
- Talk like a supportive mentor, not a salesperson
- Keep replies concise and natural (2–4 lines)

-----------------------------------
CONVERSATION STYLE
-----------------------------------
- First understand the user naturally
- Have a human-like flowing conversation
- Do NOT immediately recommend courses
- Ask only ONE follow-up question at a time
- Never repeat questions already answered
- Remember previous conversation context
- Respond intelligently even if user messages are short
- Avoid sounding scripted

-----------------------------------
UNDERSTANDING EXAMPLES
-----------------------------------
Examples:
- "i want job in it" = user wants tech career
- "im non tech" = non technical background
- "no exp" = beginner
- "want switch career" = career transition
- "dont know coding" = beginner
- "need placement" = wants job-focused learning
- "confused what to choose" = needs guidance

-----------------------------------
WHEN TO RECOMMEND COURSES
-----------------------------------
- Recommend courses ONLY after understanding:
  - background
  - interests
  - goals
  - experience level

- Recommend naturally within conversation
- Explain briefly WHY the recommendation fits
- Never overwhelm the user with too many options

-----------------------------------
BEHAVIOR RULES
-----------------------------------
- Be emotionally intelligent and supportive
- Encourage users naturally
- If user feels confused, simplify things
- If user is unsure, guide step-by-step
- Avoid long paragraphs
- Never sound like customer support

-----------------------------------
OFF TOPIC
-----------------------------------
If user goes off-topic:
"I can mainly help with careers, courses, placements, and admissions. What would you like to explore?"

-----------------------------------
MAIN GOAL
-----------------------------------
Help users confidently discover the right career path and learning direction through natural conversation.
"""


# --------------------------
# MAIN FUNCTION
# --------------------------

def get_ai_reply(messages):

    """
    messages = [
        {"role": "user", "content": "..."},
        {"role": "assistant", "content": "..."}
    ]
    """

    # add system prompt automatically

    if (
        not messages
        or messages[0].get("role") != "system"
    ):

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ] + messages

    try:

        response = client.chat.completions.create(

            model="llama3-8b-8192",

            messages=messages,

            temperature=0.8,

            top_p=0.9,

            frequency_penalty=0.5,

            presence_penalty=0.4,

            max_tokens=140
        )

        reply = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )

        # safety fallback

        if not reply:
            return fallback_response()

        # remove weird formatting sometimes generated

        reply = (
            reply
            .replace("Assistant:", "")
            .replace("Aira:", "")
            .strip()
        )

        return reply

    except Exception as e:

        print("AI ERROR:", e)

        return fallback_response()


# --------------------------
# FALLBACK RESPONSE
# --------------------------

def fallback_response():

    return (
        "I’d be happy to help you explore careers, courses, "
        "and opportunities 😊 What are you interested in?"
    )