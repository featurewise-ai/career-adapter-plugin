---
name: career-change
description: Helps the user plan a move into a new field or role type by researching what that field asks for, mapping their experience onto it honestly, capturing transferable details and tailoring their resume for target roles with Career Adapter. Use when the user wants to switch careers, change industries or move into a different kind of role.
---

# Career change

## 1. Define the target
- Ask for the target field or role and what draws the user to it. One or two questions, not a survey.

## 2. Research the field
- Use your own web search for what employers in the field ask for: common titles, skills, tools, certifications and entry routes. If search isn't available, work from postings the user shares.
- Search with field, role and skill terms only. Never include the user's name, contact details, employers or other personal details.
- Cite sources for factual claims about the field.

## 3. Map the user's experience
- Use the user's resume, plus `get_career_details` when career memory is on.
- Show transferable strengths, honest gaps and realistic next steps. Never invent experience or overstate it.
- Ask a few targeted questions to surface transferable details the resume doesn't show (scope, tools, results).

## 4. Tailor
- With a target posting, call `adapt_resume` with it as `job_url` or `job_text`.
- Without a posting, call `adapt_resume` with the target described in `career_context`, using only details the user has confirmed.
