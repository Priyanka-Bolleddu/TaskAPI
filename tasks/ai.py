from datetime import timedelta


def parse_task_text(text, today):

    result = {
        "title": text,
        "description": text,
        "priority": "medium"
    }

    text_lower = text.lower()

    if "tomorrow" in text_lower:
        result["due_date"] = (
            today + timedelta(days=1)
        )

    if "every month" in text_lower:
        result["recurrence"] = "monthly"

    return result