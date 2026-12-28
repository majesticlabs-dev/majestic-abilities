"""Read the article Markdown used by the draft checks, skipping fenced examples."""

import re

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def article_text(text: str) -> str:
    lines = []
    fence = ""
    for line in text.splitlines():
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    return "\n".join(lines)
