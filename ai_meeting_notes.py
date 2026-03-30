"""
AI Meeting Notes Summarizer
Extract key points and action items from meeting notes
"""

import re
from dataclasses import dataclass
from typing import List


@dataclass
class MeetingSummary:
    summary: str
    decisions: List[str]
    action_items: List[dict]
    next_steps: List[str]


def extract_decisions(text: str) -> List[str]:
    patterns = [
        r'[Ww]e\s+(?:will|are going to|decided to|should)\s+([^\.]+)',
        r'[Dd]ecided\s+([^\.]+)',
        r'[Aa]greed\s+([^\.]+)',
    ]
    decisions = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        decisions.extend([m.strip() for m in matches if m.strip()])
    return list(set(decisions))[:5]


def extract_action_items(text: str) -> List[dict]:
    action_items = []
    pattern = r'([A-Z][a-z]+)\s+(?:will|should|to|is going to)\s+([^\.]+)'
    matches = re.findall(pattern, text)
    for name, action in matches:
        if len(action) > 10:
            action_items.append({"owner": name, "action": action.strip(), "status": "pending"})
    return action_items[:5]


def summarize(meeting_text: str) -> MeetingSummary:
    decisions = extract_decisions(meeting_text)
    actions = extract_action_items(meeting_text)
    return MeetingSummary(
        summary=f"Meeting with {len(decisions)} decisions and {len(actions)} action items",
        decisions=decisions,
        action_items=actions,
        next_steps=[a['action'] for a in actions]
    )


if __name__ == "__main__":
    sample = """
    John: We need to launch by Q2.
    Sarah: Budget is $50k.
    Mike: I'll handle design.
    """
    result = summarize(sample)
    print(result.summary)
