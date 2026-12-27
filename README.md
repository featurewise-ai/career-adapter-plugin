# Career Adapter plugin

Career Adapter tailors your resume to each job posting and returns a formatted,
ATS-readable PDF saved to your account. This plugin pairs the Career Adapter
connector with job search skills, so your assistant can carry you from finding
a role to following up after the interview.

## Skills

- **apply-to-job**: check your fit for a posting, then tailor your resume to it.
- **find-jobs**: search for current openings that match your saved career details
  and tailor your resume to the ones you choose.
- **interview-prep**: prepare a company brief with sources, likely interview themes
  matched to your resume, gaps to prepare and questions to ask, then practise.
- **career-change**: research what a new field asks for, map your experience onto
  it honestly and tailor your resume for target roles.
- **follow-ups**: write thank-you and follow-up notes.

Searching for jobs and researching fields uses your assistant's own web search.
Saved career details are used only when you have career memory turned on in your
Career Adapter account.

## Layout

The same `skills/` folder serves both hosts:

- Claude: `.claude-plugin/plugin.json` and `.mcp.json`
- ChatGPT: `plugin.json`, `mcp.json` and `assets/`

## Development

```bash
conda create -n career-adapter-plugin python=3.12
conda activate career-adapter-plugin
pip install -r requirements.txt
python -m unittest discover -s tests -t .
claude plugin validate .
python -m plugin_tools.build_openai_package   # writes dist/career-adapter-openai.zip
```

Support: support@careeradapter.ai
