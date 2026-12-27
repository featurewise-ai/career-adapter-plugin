---
name: apply-to-job
description: Checks the user's fit for a specific job posting and tailors their resume to it with Career Adapter. Use when the user shares a job link or posting text, or asks to apply to, tailor for or check their fit for a particular job.
---

# Apply to a job

## 1. Get the posting
- Use the link or text the user gave. The posting is the source of truth for tailoring.
- If you can browse, confirm the posting is still open. Say so if it looks closed or expired.

## 2. Check fit (brief)
- Compare the posting's key requirements with the user's resume. If career memory is on, `get_career_details` with a short query (a skill or role from the posting) can add saved details.
- Give 3-5 bullets: strong matches, gaps, and anything worth mentioning in a cover note. Be honest about gaps; never invent experience.

## 3. Tailor the resume
- Call `adapt_resume` with the posting as `job_url` or `job_text`. Reuse a saved resume when the user has one (`list_cached_resumes` gives a `resume_hash`).
- If a tool reports the job link can't be read (for example `job_url_not_accessible` or a page that isn't a posting) and you can browse, open the posting yourself and pass its full text as `job_text`. Otherwise ask the user to paste the posting.
- When an editor opens, the user confirms there. Poll with `get_resume_status` when told to.

## 4. After the resume is ready
- Share the download link exactly as returned.
- Offer, without pressing: the two optional resume questions when `qa_eligibility` allows; an interview brief (`start_interview_brief`) when they get an interview.
- Changes go through `submit_feedback` in the user's own words.

## Rules
- Never add skills, titles, dates or numbers the user hasn't given.
- If a tool returns `plan_notice`, relay it once in plain words. Share `upgrade_url` only if the tool returned one.
