# Task 01 — Job Post Analyzer

## Task Name

Job Post Analyzer

## Context

I am a junior .NET developer looking for my next role, and every day I read job posts on LinkedIn, Bayt and Akhtaboot to decide which ones are worth applying to. Reading each post carefully and comparing it with my own skills takes a lot of time, so I want a tool that tells me quickly how well a job matches my profile and what I am missing.

## Input

* The full text of one job post, pasted into the terminal (title, company, requirements, nice-to-have).
* My own profile, written once inside the tool: Computer Science graduate (Jadara University, 2026), working as a .NET Developer at QODRA AI, background in C#, ASP.NET MVC and SQL Server, front-end basics (HTML, CSS, JavaScript), Git/GitHub, Python basics, ArcGIS Pro (GIS training), intermediate English.

## Expected Output

Plain text, in English, short and scannable, using exactly these labeled lines:

* JOB: job title and company (or "Not provided")
* MATCH: a percentage from 0% to 100%
* MATCHING SKILLS: up to 5 bullet points
* MISSING SKILLS: up to 5 bullet points
* VERDICT: one sentence, starting with APPLY, MAYBE or SKIP, with the main reason
Maximum 15 lines in total.

## Constraints

* Only use the information written in the job post and in my profile. Never invent requirements or skills.
* If the job post does not say something (company, salary, location), write "Not provided" instead of guessing.
* Do not count a skill as matching unless it appears in my profile.
* No Markdown symbols such as # or **, no greetings, no extra commentary.

## Example

**Input:**
Junior .NET Developer — TechSoft, Amman. Requirements: C#, ASP.NET Core, SQL Server, REST APIs, Git. Nice to have: Angular, Azure.

**Ideal output:**
JOB: Junior .NET Developer — TechSoft
MATCH: 75%
MATCHING SKILLS:

* C#
* SQL Server
* Git
MISSING SKILLS:
* ASP.NET Core (I know ASP.NET MVC)
* REST APIs not clearly in my profile
* Angular, Azure (nice to have)
VERDICT: APPLY — the core stack matches my .NET experience, and ASP.NET Core is a short step from ASP.NET MVC.



---



## Tool 01



**Prompt used to generate tool_01.py (in ChatGPT, followed by the full tool_template.py):**

Write a complete Python script called tool_01.py, based on the template I paste at the end of this message (keep its load_env, get_api_key, call_ai and inject_into_dashboard functions).

What the tool does: it is a "Job Post Analyzer". I paste the text of a job post, and the AI compares it with my profile and tells me how well I match.

Input:

- Ask the user to paste the job post in the terminal, multi-line, finished by pressing Enter twice (use the get_multiline_input example from the template).

- If the input is empty, print an error and exit without calling the API.

My profile (put it inside the system prompt):

Computer Science graduate (Jadara University, 2026), working as a .NET Developer at QODRA AI, background in C#, ASP.NET MVC and SQL Server, front-end basics (HTML, CSS, JavaScript), Git/GitHub, Python basics, ArcGIS Pro (GIS training), intermediate English.

Output (the system prompt must force this exact format, plain text, max 15 lines):

JOB: job title and company (or "Not provided")

MATCH: a percentage from 0% to 100%

MATCHING SKILLS: up to 5 bullet points starting with "- "

MISSING SKILLS: up to 5 bullet points starting with "- "

VERDICT: one sentence starting with APPLY, MAYBE or SKIP, with the main reason

Rules for the AI (in the system prompt):

- Only use information from the job post and my profile, never invent requirements or skills.

- If something is not in the job post, write "Not provided".

- A skill only counts as matching if it is in my profile.

- No Markdown symbols such as # or **, no greetings, no extra commentary.

Technical requirements:

- GROQ_MODEL = "openai/gpt-oss-120b" (the old llama model is deprecated).

- MAX_TOKENS = 2000 (this model uses tokens to think before writing, so a small value cuts the answer).

- TEMPERATURE = 0.3.

- TOOL_SECTION = "TOOL_01_OUTPUT".

- HTML_OUTPUT_FILE must be built from the script's own folder: os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard", "index.html"), so the tool works from any folder.

- Print the result in the terminal, then inject it into the dashboard with inject_into_dashboard().

- Give me only the full code, ready to paste.

Here is the template:

[full content of tool_template.py]



**What I had to fix and how many iterations it took:**

It took 3 iterations. First, I forgot to paste the template after "Here is the template:", so the AI did not write the code and asked me for it; I sent the template and got the full script. Second, my tool_01.py file was saved empty from VS Code, so running it printed nothing; I pasted the code again with Notepad and checked it with "head" and "wc -l" (259 lines). Third, the tool worked on a real .NET Developer job post from LinkedIn: it returned MATCH: 50%, the matching and missing skills, and "VERDICT: APPLY", and injected the result into dashboard/index.html. The code itself needed no fix, because my prompt already included the new model, MAX_TOKENS 2000 and the dashboard path, which were the problems I had in the previous projects. One thing I noticed: the AI counted "Object-oriented programming" as a matching skill even though it is not written in my profile, so I would add it to my profile or make the rule stricter.



**Why this tool is useful for me specifically (2 sentences):**

I am looking for a .NET developer job and I read several job posts every day, so this tool tells me in a few seconds if a post is worth my time and which skills I am missing. It also shows me which skills come up again and again (like ASP.NET Core and REST APIs), so I know what to learn next.

