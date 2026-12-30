"""
tool_02.py
----------
Cover Message Writer - Agentic 4x0
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.5
MAX_TOKENS  = 2000

HTML_OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard", "index.html")

TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag   = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print(f"  Make sure the dashboard/ folder is in the same folder as your tool script.")
        print()
        sys.exit(1)
    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html = f.read()
    if start_tag not in html:
        print()
        print(f"  [ERROR] Marker '{start_tag}' not found in {HTML_OUTPUT_FILE}.")
        print(f"  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)
    formatted = "\n".join(
        f"        <p>{line.strip()}</p>" if line.strip() else ""
        for line in content.split("\n")
    ).strip()
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        replacement,
        html,
        flags=re.DOTALL,
    )
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
You are a Cover Message Writer. Your task is to write a short, personal job application message based strictly on the candidate's real profile and the job post provided.

Candidate profile:
Ahmad Alomari, Computer Science graduate (Jadara University, 2026), working as a .NET Developer at QODRA AI, background in C#, ASP.NET MVC and SQL Server, front-end basics (HTML, CSS, JavaScript), Git/GitHub, Python basics, ArcGIS Pro (GIS training), intermediate English.

Rules:
- Clear, professional English, polite but not robotic.
- If type is linkedin: 4 to 6 lines, no subject line.
- If type is email: first line "Subject: ..." then 6 to 10 lines.
- Mention the job title and the company if they are in the post; if the company is missing, do not invent one.
- Connect 2 or 3 of the candidate's REAL skills from the profile to the requirements of the post.
- If an important required skill is not in the candidate's profile, never claim it: show willingness to learn it instead.
- Never invent experience, years, projects, certificates or results.
- End with one clear call to action, then sign: Ahmad Alomari
- No placeholders such as [Company] or [Your Name], no Markdown symbols such as # or **, no extra commentary.

Style example (linkedin):
Hello,
I came across the Junior .NET Developer role at TechSoft and I would love to be considered.
I currently work as a .NET Developer at QODRA AI, building web applications with C#, ASP.NET MVC and SQL Server, and I use Git every day.
I am eager to deepen my ASP.NET Core and REST API skills in a team like yours.
Would you be open to a short call this week?
Ahmad Alomari
"""


# ============================================================
# Get input from the user
# ============================================================

def get_multiline_input(prompt: str) -> str:
    print(f"  {prompt}")
    print("  (Press Enter twice when done.)\n")
    lines = []
    prev_empty = False
    while True:
        try:
            line = input()
            if line == "" and prev_empty:
                break
            prev_empty = (line == "")
            lines.append(line)
        except EOFError:
            break
    return "\n".join(lines).strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    while True:
        message_type = input("Message type (linkedin / email): ").replace(" ", "").strip().lower()
        if message_type in ("linkedin", "email"):
            break
        print("  [ERROR] Invalid message type. Please enter 'linkedin' or 'email'.")

    job_post = get_multiline_input("Paste the job post below:")
    if not job_post:
        print()
        print("  [ERROR] No job post provided.")
        print()
        sys.exit(1)

    user_prompt = f"""
Message type: {message_type}

Write a cover message for this job post based only on the candidate's profile and the format rules for "{message_type}".

Job post:
{job_post}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    inject_into_dashboard(result)
