# Task 02 — Cover Message Writer

## Task Name
Cover Message Writer

## Context
When I decide to apply for a job, I usually need a short cover message for LinkedIn, an email or an application form, and writing a new one in good professional English for every company takes me a long time. I want a tool that turns the job post into a short, personal cover message based only on my real experience, so I can send it after a quick review.

## Input
- The full text of the job post I want to apply to, pasted into the terminal.
- The type of message: "linkedin" (short message to a recruiter) or "email" (short application email).
- My profile, written once inside the tool (same profile as the Job Post Analyzer).

## Expected Output
A ready-to-send message in clear, professional English, polite but not formal or robotic:
- LinkedIn: 4 to 6 lines, no subject line.
- Email: a subject line, then 6 to 10 lines.
- It must mention the job title and the company (if provided), connect 2 or 3 of my real skills to the requirements, and end with a clear call to action.
- Signed: Ahmad Alomari.

## Constraints
- Never invent experience, years, projects, certificates or results that are not in my profile.
- Never claim a skill from the job post that is not in my profile; if an important one is missing, show willingness to learn it instead.
- If the company name is missing, do not invent one.
- No placeholders such as [Company] or [Your Name], no Markdown, no extra commentary.

## Example
**Input:**
Type: linkedin
Job post: Junior .NET Developer — TechSoft, Amman. Requirements: C#, ASP.NET Core, SQL Server, REST APIs, Git.

**Ideal output:**
Hello,
I came across the Junior .NET Developer role at TechSoft and I would love to be considered.
I currently work as a .NET Developer at QODRA AI, building web applications with C#, ASP.NET MVC and SQL Server, and I use Git every day.
I am eager to deepen my ASP.NET Core and REST API skills in a team like yours.
Would you be open to a short call this week?
Ahmad Alomari

---

## Tool 02

**Prompt used to generate tool_02.py (in ChatGPT, followed by the full working tool_01.py):**

Write a complete Python script called tool_02.py. Use the working script I paste at the end (tool_01.py) as the exact base: keep load_env, get_api_key, call_ai, inject_into_dashboard and get_multiline_input unchanged, and keep the same model, MAX_TOKENS and dashboard path logic.

What the tool does: it is a "Cover Message Writer". I paste a job post, choose a message type, and the AI writes a short, personal application message based only on my real profile.

Input (in this order):
1. Ask: "Message type (linkedin / email): ". Accept only "linkedin" or "email" (case-insensitive, spaces removed). If the answer is anything else, print an error and ask again until it is valid.
2. Ask the user to paste the job post, multi-line, finished by pressing Enter twice (get_multiline_input). If it is empty, print an error and exit without calling the API.

My profile (put it inside the system prompt):
Ahmad Alomari, Computer Science graduate (Jadara University, 2026), working as a .NET Developer at QODRA AI, background in C#, ASP.NET MVC and SQL Server, front-end basics (HTML, CSS, JavaScript), Git/GitHub, Python basics, ArcGIS Pro (GIS training), intermediate English.

Output rules (in the system prompt):
- Clear, professional English, polite but not robotic.
- If type is linkedin: 4 to 6 lines, no subject line.
- If type is email: first line "Subject: ..." then 6 to 10 lines.
- Mention the job title and the company if they are in the post; if the company is missing, do not invent one.
- Connect 2 or 3 of my REAL skills to the requirements of the post.
- If an important required skill is not in my profile, never claim it: show willingness to learn it instead.
- Never invent experience, years, projects, certificates or results.
- End with one clear call to action, then sign: Ahmad Alomari
- No placeholders such as [Company] or [Your Name], no Markdown symbols such as # or **, no extra commentary.

Example of a good result (linkedin), include it in the system prompt as a style example:
Hello,
I came across the Junior .NET Developer role at TechSoft and I would love to be considered.
I currently work as a .NET Developer at QODRA AI, building web applications with C#, ASP.NET MVC and SQL Server, and I use Git every day.
I am eager to deepen my ASP.NET Core and REST API skills in a team like yours.
Would you be open to a short call this week?
Ahmad Alomari

Technical requirements:
- TOOL_SECTION = "TOOL_02_OUTPUT".
- TEMPERATURE = 0.5 (a bit more natural than the analyzer).
- Send the message type inside the user prompt so the AI knows which format to use.
- Print the result in the terminal, then inject it into the dashboard with inject_into_dashboard().
- Give me only the full code, ready to paste, without ``` markers.

Here is tool_01.py:
[full content of my working tool_01.py]

**Test on a real job post (.NET Developer, linkedin):**
Hello,
I saw the .NET Developer opening and would love to be considered.
At QODRA AI I develop web applications with C#, ASP.NET MVC and SQL Server, using Git for version control.
I am keen to expand into ASP.NET Core and Web API development and contribute to enterprise solutions.
Could we schedule a brief chat to discuss how I can add value?
Ahmad Alomari

**How this prompt differed from the one in Exercise 01, and why:**
For Tool 01 I gave the AI the generic template, so it had to build everything from scratch; for Tool 02 I gave it my working tool_01.py and told it to keep all the tested functions unchanged, so the code worked on the first run. I also added a concrete example of a good message inside the prompt (few-shot), because in the previous projects I learned that an example works better than a description of the style. I added more precise rules: a different format for LinkedIn and email, input validation that asks again if I type a wrong message type, a rule for required skills I do not have ("show willingness to learn it instead"), and "without ``` markers" so I would not copy the Markdown fences into the file. The only problem was the same as in Tool 01: my clipboard was overwritten when I copied the prompt, so I had to send tool_01.py in a second message. In the real test, the AI used only my real skills, did not invent a company name because the post had none, and wrote "keen to expand into ASP.NET Core and Web API" instead of claiming them.

**How this tool complements the first one (2 sentences):**
The Job Post Analyzer tells me if a job is worth applying to and which skills I am missing, and the Cover Message Writer then turns the same job post into a message I can send right away. Together they cover my whole daily routine for one job post: first decide, then apply, in a few minutes instead of half an hour.
