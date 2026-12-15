"""Summarize the Markdown study tracker without changing it."""

import argparse
from datetime import date
from pathlib import Path

STAGES = ("-", "Read", "Built", "Applied", "Reviewed")


def summarize(markdown: str, today: date) -> str:
    scores = []
    sessions = set()
    due = []
    section = ""
    fenced = False
    for number, line in enumerate(markdown.splitlines(), 1):
        if line.startswith("```"):
            fenced = not fenced
        if fenced:
            continue
        if line.startswith("## "):
            section = line[3:].strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("| ").split("|")]
        if cells[0] in {"Session", "Date", "---", "-"}:
            continue
        try:
            if section in {"Creational", "Structural", "Behavioral", "Optional"}:
                if len(cells) != 7:
                    raise ValueError("expected five language columns")
                score = max(STAGES.index(value) for value in cells[2:])
                if section != "Optional":
                    scores.append(score)
            elif section == "Study log":
                studied, session, topic, _, review = cells
                date.fromisoformat(studied)
                if int(session) not in range(1, 45):
                    raise ValueError("session must be between 1 and 44")
                sessions.add(int(session))
                if review != "-" and date.fromisoformat(review) <= today:
                    due.append(f"{review}  {topic}")
        except ValueError as error:
            raise ValueError(f"line {number}: {error}") from error

    if len(scores) != 23:
        raise ValueError(f"expected 23 GoF rows, found {len(scores)}")
    lines = [f"Sessions logged: {len(sessions)}/44"]
    for level, label in enumerate(STAGES[1:], 1):
        count = sum(score >= level for score in scores)
        lines.append(f"{label}: {count}/23")
    lines.append(f"Reviews due: {len(due)}")
    return "\n".join(lines + sorted(due))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).resolve().parents[1] / "PROGRESS.md"
    parser.add_argument("tracker", nargs="?", type=Path, default=default)
    args = parser.parse_args()
    try:
        print(summarize(args.tracker.read_text(encoding="utf-8-sig"), date.today()))
    except (OSError, ValueError) as error:
        parser.error(str(error))
