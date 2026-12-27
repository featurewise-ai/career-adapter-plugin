---
name: find-jobs
description: Searches the web for current job openings that fit the user's experience and saved Career Adapter career details, then tailors their resume to the openings they choose. Use when the user asks to find jobs, look for openings or see roles that match their background.
---

# Find jobs

## 1. Understand the target
- Ask only what you need: target titles, location or remote, seniority, and any must-haves.
- If career memory is on, call `get_career_details` with short queries (for example "recent roles" or a core skill) to suggest titles and keywords. If it reports memory is off, continue with what the user tells you and mention the setting at most once.

## 2. Search
- Use your own web search. If search isn't available, ask the user for links or postings.
- Search with job titles, skills, industry and location only. Never put the user's name, contact details, current or past employers, or other personal details in a search query.
- Prefer postings on company career pages and well-known job boards. Skip postings that look expired or duplicated.

## 3. Shortlist
- Show 3-8 openings: title, company, location, posting date if shown, one line on fit, and the link.
- Don't guess salary or details the posting doesn't state.

## 4. Tailor the chosen ones
- For each opening the user picks, follow the apply-to-job steps: confirm it is open, call `adapt_resume` with the posting, and share the result.
- Tailor one posting per `adapt_resume` call.
