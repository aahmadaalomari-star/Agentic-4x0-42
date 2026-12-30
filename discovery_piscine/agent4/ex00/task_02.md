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