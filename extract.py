import re
import sqlite3
from functools import lru_cache
import numpy as np

DB = "embedding_cache.db"


# =========================================================
# INIT CACHE DB
# =========================================================

def init_cache_db():

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS embeddings (
        text TEXT PRIMARY KEY,
        vector BLOB
    )
    """)

    conn.commit()

    conn.close()


init_cache_db()


# =========================================================
# MODEL (LAZY LOAD)
# =========================================================

_model = None


def get_model():

    global _model

    if _model is None:

        from sentence_transformers import SentenceTransformer

        _model = SentenceTransformer(
            "paraphrase-MiniLM-L3-v2"
        )

    return _model


# =========================================================
# CLEAN TEXT
# =========================================================

def clean_text(text):

    text = text.lower()

    text = re.sub(
        r'[^a-zA-Z0-9\s]',
        '',
        text
    )

    return text.strip()


# =========================================================
# DOMAIN KEYWORDS
# =========================================================

DOMAIN_KEYWORDS = {

    # ==========================
    # TECHNICAL
    # ==========================

    "technical": [

        "it",
        "tech",
        "technology",
        "software",
        "developer",
        "development",
        "coding",
        "programming",
        "computer",

        "python",
        "java",
        "javascript",
        "react",
        "node",
        "django",
        "flask",

        "web",
        "website",
        "frontend",
        "backend",
        "fullstack",
        "full stack",

        "ai",
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "data science",
        "data analyst",
        "analytics",

        "cloud",
        "aws",
        "azure",
        "devops",
        "cybersecurity",

        "engineering",
        "engineer",
        "btech",
        "mtech",
        "computer science",

        "software engineer",
        "developer job",
        "it job",
        "tech job",

        "coding field",
        "computer field"
    ],

    # ==========================
    # COMMERCE
    # ==========================

    "commerce": [

        "commerce",
        "business",
        "management",
        "accounts",
        "accounting",
        "finance",
        "banking",

        "bcom",
        "mcom",
        "bba",
        "mba",

        "business analyst",
        "accountant",
        "hr",
        "marketing",
        "sales",

        "business analytics",
        "financial analyst",

        "bank job",
        "finance job",
        "office job",

        "business field",
        "commerce field"
    ],

    # ==========================
    # MEDICAL
    # ==========================

    "medical": [

        "medical",
        "medicine",
        "healthcare",
        "doctor",
        "nurse",
        "nursing",
        "pharmacy",
        "biology",
        "mbbs",
        "hospital",

        "medical job",
        "healthcare job",

        "hospital field"
    ],

    # ==========================
    # ARTS
    # ==========================

    "arts": [

        "arts",
        "design",
        "designer",
        "ui",
        "ux",
        "uiux",
        "graphic design",
        "animation",
        "creative",
        "psychology",

        "video editing",
        "editing",
        "media",

        "design job",
        "creative field",

        "arts field"
    ]
}


# =========================================================
# GOAL KEYWORDS
# =========================================================

JOB_KEYWORDS = [

    "job",
    "jobs",
    "career",
    "placement",
    "employment",
    "salary",
    "work",

    "get a job",
    "need a job",
    "want job",

    "it job",
    "software job",
    "developer job",

    "job after course",
    "placement support",

    "job in it",
    "good salary"
]


UPSKILL_KEYWORDS = [

    "learn",
    "learning",
    "upskill",
    "improve",
    "study",
    "skill",
    "skills",

    "want learn",
    "need skills",

    "career growth",

    "learn coding",
    "learn ai",
    "learn python"
]


CAREER_SWITCH_KEYWORDS = [

    "switch",
    "transition",
    "change career",
    "career switch",

    "moving to tech",
    "non tech to tech",

    "changing field",
    "new field"
]


# =========================================================
# EXPERIENCE KEYWORDS
# =========================================================

BEGINNER_KEYWORDS = [

    "beginner",
    "fresher",
    "no experience",

    "starting",
    "new",

    "dont know",
    "don't know",

    "zero knowledge",

    "from non tech",
    "non technical",

    "just started",

    "new to coding"
]


EXPERIENCED_KEYWORDS = [

    "experience",
    "experienced",
    "worked",

    "already know",
    "professional",

    "working",
    "currently working",

    "industry experience"
]


# =========================================================
# TIMELINE KEYWORDS
# =========================================================

IMMEDIATE_KEYWORDS = [

    "now",
    "immediately",
    "asap",
    "today"
]


PLANNED_KEYWORDS = [

    "next month",
    "later",
    "soon",
    "future"
]


# =========================================================
# EMBEDDING CACHE
# =========================================================

@lru_cache(maxsize=500)

def embed_text(text):

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT vector FROM embeddings WHERE text=?",
        (text,)
    )

    row = cursor.fetchone()

    # cached

    if row:

        conn.close()

        return np.frombuffer(
            row[0],
            dtype="float32"
        )

    # create embedding

    model = get_model()

    vec = model.encode(text).astype(
        "float32"
    )

    cursor.execute(

        "INSERT OR REPLACE INTO embeddings VALUES (?, ?)",

        (
            text,
            vec.tobytes()
        )
    )

    conn.commit()

    conn.close()

    return vec


# =========================================================
# BACKGROUND DETECTION
# =========================================================

def detect_background(text):

    # keyword detection first

    for domain, words in DOMAIN_KEYWORDS.items():

        if any(w in text for w in words):

            return domain, 1.0

    # semantic fallback

    from sklearn.metrics.pairwise import cosine_similarity

    domain_descriptions = {

        "technical":
        "coding programming software technology developer",

        "commerce":
        "business finance accounting banking analytics",

        "medical":
        "healthcare biology medicine nursing",

        "arts":
        "design creativity uiux psychology"
    }

    text_vec = embed_text(text)

    best_domain = None

    best_score = -1

    for domain, desc in domain_descriptions.items():

        desc_vec = embed_text(desc)

        score = cosine_similarity(
            [text_vec],
            [desc_vec]
        )[0][0]

        if score > best_score:

            best_score = score

            best_domain = domain

    if best_score > 0.35:

        return best_domain, round(
            best_score,
            2
        )

    return None, 0


# =========================================================
# GOAL DETECTION
# =========================================================

def detect_goal(text):

    if any(w in text for w in JOB_KEYWORDS):

        return "job"

    if any(w in text for w in CAREER_SWITCH_KEYWORDS):

        return "career switch"

    if any(w in text for w in UPSKILL_KEYWORDS):

        return "upskilling"

    return None


# =========================================================
# EXPERIENCE DETECTION
# =========================================================

def detect_experience(text):

    if any(w in text for w in BEGINNER_KEYWORDS):

        return "beginner"

    if any(w in text for w in EXPERIENCED_KEYWORDS):

        return "experienced"

    return None


# =========================================================
# TIMELINE DETECTION
# =========================================================

def detect_timeline(text):

    if any(w in text for w in IMMEDIATE_KEYWORDS):

        return "immediate"

    if any(w in text for w in PLANNED_KEYWORDS):

        return "planned"

    return None


# =========================================================
# INTENT DETECTION
# =========================================================

def detect_intent(text):

    if any(w in text for w in [

        "fee",
        "fees",
        "price",
        "cost"

    ]):

        return "pricing"

    if any(w in text for w in [

        "duration",
        "how long"

    ]):

        return "duration"

    if any(w in text for w in [

        "placement",
        "job support"

    ]):

        return "placement"

    return "general"


# =========================================================
# MAIN EXTRACTION
# =========================================================

def extract_details(message):

    text = clean_text(message)

    data = {}

    # =====================================================
    # NAME DETECTION
    # =====================================================

    name_patterns = [

        r"my name is ([a-zA-Z ]+)",
        r"im ([a-zA-Z ]+)",
        r"i am ([a-zA-Z ]+)"
    ]

    for pattern in name_patterns:

        match = re.search(
            pattern,
            text
        )

        if match:

            possible_name = (
                match.group(1)
                .title()
                .strip()
            )

            if len(possible_name.split()) <= 3:

                data["name"] = possible_name

                break

    # single-word name fallback

    if (

        "name" not in data

        and len(text.split()) == 1

        and text.isalpha()

        and len(text) > 2

    ):

        ignore_words = [

            "it",
            "tech",
            "python",
            "ai",
            "coding",
            "developer",
            "job"
        ]

        if text not in ignore_words:

            data["name"] = text.title()

    # =====================================================
    # EMAIL DETECTION
    # =====================================================

    email = re.findall(

        r'[\w\.-]+@[\w\.-]+',

        message
    )

    if email:

        data["email"] = email[0]

    # =====================================================
    # BACKGROUND
    # =====================================================

    bg, confidence = detect_background(
        text
    )

    if bg:

        data["background"] = bg

        data["bg_confidence"] = confidence

    # =====================================================
    # GOAL
    # =====================================================

    goal = detect_goal(text)

    if goal:

        data["goal"] = goal

    # =====================================================
    # EXPERIENCE
    # =====================================================

    experience = detect_experience(
        text
    )

    if experience:

        data["experience"] = experience

    # =====================================================
    # TIMELINE
    # =====================================================

    timeline = detect_timeline(text)

    if timeline:

        data["timeline"] = timeline

    # =====================================================
    # INTENT
    # =====================================================

    data["intent"] = detect_intent(
        text
    )

    return data