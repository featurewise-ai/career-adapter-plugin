---
name: interview-prep
description: Prepares the user for a job interview using a Career Adapter interview brief (company facts with sources, likely interview themes matched to their resume, gaps to prepare and questions to ask), then runs practice questions. Use when the user has an interview coming up or asks for interview preparation for a job they tailored a resume to.
---

# Interview prep

## 1. Find the resume for this job
- The brief is built from a resume tailored to the job. Use the `session_id` from this conversation, or `list_recent_resumes` to find it.
- If the job has no tailored resume yet, offer to tailor one first (apply-to-job).

## 2. Prepare the brief
- Call `start_interview_brief` with the `session_id`. It takes about a minute; call `get_interview_brief` to check.
- If it reports the brief isn't available for this resume, explain it needs a resume tailored to a job posting.
- If it failed and `can_retry` is true, offer to try again once.

## 3. Present it
- When ready, the brief comes back as a short summary: show it as written, including the `brief_url` PDF download of the full brief (valid for 24 hours). Don't paste the whole brief into the chat.
- Company facts: state each with its source link. Don't add facts from memory.
- Likely themes: describe them as likely topics, not the exact questions the company asks.
- If the brief is a preview, relay `plan_notice` once. Share `upgrade_url` only if it was returned.

## 4. Practise
- Offer practice. Call `get_interview_brief` with a `section` (`themes`, `gaps`, `questions` or `company`) to get just what you need.
- Ask one question at a time drawn from the themes, wait for the answer, then give short, specific feedback grounded in the user's resume.
- If the user shares a new achievement or number, offer to add it to their resume with `submit_feedback`. Never add it without their agreement.

## Rules
- Research companies only. Never research or name individual interviewers or employees.
- Never claim to know the real questions a company will ask.
