# Task 01 — Job Post Analyzer

## Task Name
Job Post Analyzer

## Context
I am a junior .NET developer looking for my next role, and every day I read job posts on LinkedIn, Bayt and Akhtaboot to decide which ones are worth applying to. Reading each post carefully and comparing it with my own skills takes a lot of time, so I want a tool that tells me quickly how well a job matches my profile and what I am missing.

## Input
- The full text of one job post, pasted into the terminal (title, company, requirements, nice-to-have).
- My own profile, written once inside the tool: Computer Science graduate (Jadara University, 2026), working as a .NET Developer at QODRA AI, background in C#, ASP.NET MVC and SQL Server, front-end basics (HTML, CSS, JavaScript), Git/GitHub, Python basics, ArcGIS Pro (GIS training), intermediate English.

## Expected Output
Plain text, in English, short and scannable, using exactly these labeled lines:
- JOB: job title and company (or "Not provided")
- MATCH: a percentage from 0% to 100%
- MATCHING SKILLS: up to 5 bullet points
- MISSING SKILLS: up to 5 bullet points
- VERDICT: one sentence, starting with APPLY, MAYBE or SKIP, with the main reason
Maximum 15 lines in total.

## Constraints
- Only use the information written in the job post and in my profile. Never invent requirements or skills.
- If the job post does not say something (company, salary, location), write "Not provided" instead of guessing.
- Do not count a skill as matching unless it appears in my profile.
- No Markdown symbols such as # or **, no greetings, no extra commentary.

## Example
**Input:**
Junior .NET Developer — TechSoft, Amman. Requirements: C#, ASP.NET Core, SQL Server, REST APIs, Git. Nice to have: Angular, Azure.

**Ideal output:**
JOB: Junior .NET Developer — TechSoft
MATCH: 75%
MATCHING SKILLS:
- C#
- SQL Server
- Git
MISSING SKILLS:
- ASP.NET Core (I know ASP.NET MVC)
- REST APIs not clearly in my profile
- Angular, Azure (nice to have)
VERDICT: APPLY — the core stack matches my .NET experience, and ASP.NET Core is a short step from ASP.NET MVC.