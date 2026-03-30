# AI Meeting Notes 📝

Automatically summarize meeting notes and extract action items.

## Features

- ✅ Paste meeting transcript
- ✅ Extract key decisions
- ✅ Identify action items with owners
- ✅ Generate meeting summary
- ✅ Export to Markdown/JSON

## Installation

```bash
pip install ai-meeting-notes
```

## Usage

```python
from ai_meeting_notes import summarize

notes = """
John: We need to launch by Q2
Sarah: Budget is $50k
Mike: I'll handle the design
"""

result = summarize(notes)
print(result.summary)
print(result.action_items)
```

## License

MIT License
