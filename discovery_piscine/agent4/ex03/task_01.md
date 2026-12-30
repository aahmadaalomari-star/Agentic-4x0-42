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


---

## Dashboard

**Prompt used to generate the dashboard design (in ChatGPT):**

Generate a complete personal dashboard as two files: dashboard/index.html and dashboard/style.css. Plain HTML and CSS only, no JavaScript, no external libraries or fonts. Give me each file in its own code block.

Content of the page:
1. Header: my name "Ahmad Alomari" and this tagline: "My AI toolkit for job hunting: it tells me which jobs fit me and writes my application messages."
2. A section "My SKILLS.md Collection" with 6 cards, each with a title and a one-line description:
   - Journalist (Agentic 0x0): a tech journalist persona for Irbid Tech Review that writes articles in my voice.
   - HR Recruiter (Agentic 1x0): turns raw CVs into consistent, ATS-friendly candidate cards.
   - Communications (Agentic 2x0): job postings that combine a journalist voice with HR structure, in English and Arabic.
   - Sales (Agentic 3x0): personalized outreach emails built only from real client data.
   - Job Post Analyzer (task_01.md): compares a job post with my profile and gives a match score.
   - Cover Message Writer (task_02.md): writes a short LinkedIn or email application message from a job post.
3. A section "My Tools" with two tool cards side by side:
   - Tool 01 — Job Post Analyzer: "Paste a job post, get a match %, matching and missing skills, and an APPLY / MAYBE / SKIP verdict."
   - Tool 02 — Cover Message Writer: "Paste a job post, choose LinkedIn or email, get a ready-to-send message based on my real skills."
   Each tool card has an output area. In the Tool 01 card, the output area must contain exactly these lines:
   <!-- TOOL_01_OUTPUT_START -->
   <p class="empty-state">Run tool_01.py to see output here.</p>
   <!-- TOOL_01_OUTPUT_END -->
   In the Tool 02 card, the same with TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END and "Run tool_02.py to see output here."
4. Footer: "Agentic 4x0 — Make It Yours — Discovery Piscine AI".

Design:
- Clean, professional, modern, like a developer portfolio.
- Dark navy header (#0f172a) with white text, light grey page background (#f1f5f9), white cards with rounded corners (10px) and a soft shadow.
- Accent color: blue (#2563eb) for titles, card top borders and small tags like "Tool 01".
- System font stack (Segoe UI, Arial, sans-serif).
- SKILLS cards in a responsive grid (3 per row on desktop, 1 on mobile).
- Tool cards in 2 columns on desktop, 1 column on mobile.
- The output area has a light background (#f8fafc), a left blue border, and its paragraphs are readable (font-size 0.95rem, line-height 1.6), with small spacing between lines.
- index.html links to style.css in the same folder.

**How the tools are connected:**
Both tools already build the path to dashboard/index.html from their own folder and replace everything between their markers (TOOL_01_OUTPUT_START / END and TOOL_02_OUTPUT_START / END), so I only had to ask the AI to put those exact markers in the new dashboard. The tools can be run many times: each run replaces the previous output and keeps the markers.

**Final reflection:**
This week I built the same pattern five times in different roles: a journalist persona, an HR recruiter with a strict format, a communications writer that mixes two voices, a sales agent that reads real client data, and finally two tools for my own job search. What surprised me most is how much the quality of the result depends on the instructions and the data, not on the code: a vague prompt gave me placeholders and invented facts, while a precise specification with rules and an example gave me something I could use right away. I was also surprised that the AI can write the whole Python tool for me if I describe the input, the output and the constraints clearly, exactly like a SKILLS.md file. The hardest part was not the AI but the small technical details, like an empty file that was never saved or a model that needed more tokens to finish its answer. Now I understand that an agent is not a chatbot: it is a specification, a data input, an AI call and an action, working together on its own. I will keep using the Job Post Analyzer and the Cover Message Writer every day in my .NET job search, and as a developer I want to build the same kind of agents into real applications at work.
