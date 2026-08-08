import sys
from pathlib import Path
from typing import Optional

SMELL_AI_DIR = Path(__file__).parent.parent.parent / "smell_ai"

# Maps the static/keyword-based Tufano et al. categories to the exact label
# strings the LLM pipeline uses (llm_client.ACTIVITIES), so the two are
# directly comparable. Tufano's "other" bucket has no LLM equivalent (the
# LLM always picks one of the four) — kept as "Other" for display only.
TUFANO_TO_LLM_LABEL = {
    "new_feature": "Feature Introduction",
    "bug_fixing": "Bug Fixing",
    "enhancement": "Enhancement",
    "refactoring": "Refactoring",
    "other": "Other",
}


def _load_get_first_commit_goal():
    smell_ai_str = str(SMELL_AI_DIR)
    if smell_ai_str not in sys.path:
        sys.path.insert(0, smell_ai_str)
    from commit_message_classification import get_first_commit_goal
    return get_first_commit_goal


_get_first_commit_goal = None


def classify_commit_message(commit_message: Optional[str]) -> Optional[str]:
    """Static Tufano-et-al-style classification of a commit message.
    Returns one of TUFANO_TO_LLM_LABEL's values, or None if no message."""
    global _get_first_commit_goal
    if not commit_message:
        return None
    if _get_first_commit_goal is None:
        _get_first_commit_goal = _load_get_first_commit_goal()
    goal = _get_first_commit_goal(commit_message)
    return TUFANO_TO_LLM_LABEL.get(goal, "Other")
