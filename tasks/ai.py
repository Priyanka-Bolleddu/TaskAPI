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

def break_down_task(task):

    title = task.title

    parts = title.replace(
        ",",
        " and "
    ).split(" and ")

    subtasks = []

    for part in parts:

        part = part.strip()

        if part:

            subtasks.append({
                "title": part,
                "description": part,
                "priority": "medium"
            })

    return subtasks