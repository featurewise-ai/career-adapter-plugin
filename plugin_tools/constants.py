from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
SKILL_FILE_NAME = "SKILL.md"
CLAUDE_MANIFEST_PATH = REPO_ROOT / ".claude-plugin" / "plugin.json"
CLAUDE_MCP_CONFIG_PATH = REPO_ROOT / ".mcp.json"
OPENAI_MANIFEST_PATH = REPO_ROOT / "plugin.json"
OPENAI_MCP_CONFIG_PATH = REPO_ROOT / "mcp.json"

CLAUDE_MCP_URL = "https://mcp.careeradapter.ai/mcp-claude-v1"
OPENAI_MCP_URL = "https://mcp.careeradapter.ai/mcp-openai/"

EXPECTED_SKILLS = frozenset({"apply-to-job", "find-jobs", "interview-prep", "career-change", "follow-ups"})
SKILL_NAME_PATTERN = r"^[a-z0-9]+(-[a-z0-9]+)*$"
SKILL_NAME_MAX_LENGTH = 64
SKILL_DESCRIPTION_MAX_LENGTH = 1024
SKILL_BODY_MAX_LINES = 500
RESERVED_NAME_WORDS = ("anthropic", "claude")
README_MIN_WORDS = 40

KNOWN_TOOL_NAMES = frozenset(
    {
        "adapt_resume",
        "get_resume_status",
        "submit_feedback",
        "list_recent_resumes",
        "list_cached_resumes",
        "list_themes",
        "get_account_status",
        "start_resume_questions",
        "get_resume_questions",
        "save_resume_answers",
        "get_career_details",
        "start_interview_brief",
        "get_interview_brief",
    }
)
KNOWN_TOOL_FIELDS = frozenset(
    {
        "job_url",
        "job_text",
        "resume_hash",
        "session_id",
        "career_context",
        "profile_id",
        "plan_notice",
        "upgrade_url",
        "qa_eligibility",
        "can_retry",
        "brief_url",
        "job_url_not_accessible",
    }
)
PRIVACY_POLICY_URL = "https://www.careeradapter.ai/privacy-policy"
FORBIDDEN_COMMERCE_WORDS = ("checkout", "payment", "stripe", "buy", "purchase", "discount", "trial", "subscribe")

OPENAI_LIMITS = {
    "displayName": 30,
    "shortDescription": 30,
    "capabilities": 20,
    "capability_length": 120,
    "default_prompts": 3,
    "default_prompt_length": 128,
}
OPENAI_PACKAGE_FILES = ("plugin.json", "mcp.json")
OPENAI_PACKAGE_DIRS = ("skills", "assets")
OPENAI_PACKAGE_OUTPUT = REPO_ROOT / "dist" / "career-adapter-openai.zip"
