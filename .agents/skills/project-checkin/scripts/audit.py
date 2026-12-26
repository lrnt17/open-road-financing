"""Read the project trackers and report inconsistencies without editing them."""

import re
from collections import Counter, defaultdict
from pathlib import Path

DOCS = Path(__file__).resolve().parents[4] / "docs"
STATUSES = {"Not started", "In progress", "Blocked", "Done"}


def rows(filename, pattern):
    seen = set()
    for line in (DOCS / filename).read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip("|"))]
        key = cells[0]
        if re.fullmatch(pattern, key):
            if key in seen:
                raise ValueError(f"Duplicate ID {key} in {filename}")
            seen.add(key)
            yield cells
    if not seen:
        raise ValueError(f"No rows found for {pattern} in {filename}")


def audit():
    wbs = "work-breakdown-structure.md"
    phases = {key: (int(total), int(done)) for key, _, _, _, total, done in rows(wbs, r"P\d+")}
    counts = defaultdict(Counter)
    links = defaultdict(list)
    for task, _, refs, _, _, status in rows(wbs, r"\d+\.\d+\.\d+"):
        phase = "P" + task.split(".")[0]
        if phase not in phases or status not in STATUSES:
            raise ValueError(f"Check {task}: {phase}, {status}")
        counts[phase][status] += 1
        for ref in set(re.findall(r"US-\d+", refs)):
            links[ref].append((task, status))

    for phase, summary in phases.items():
        actual = counts[phase]
        label = "OK" if summary == (actual.total(), actual["Done"]) else "MISMATCH"
        print(f"{phase} {label}: {actual['Done']}/{actual.total()} done, summary {summary[1]}/{summary[0]}")

    story_count = 0
    for story, _, _, _, priority, *tracking in rows("user-stories.md", r"US-\d+"):
        story_count += 1
        tasks = links.pop(story, [])
        status, evidence = tracking or ("Untracked", "")
        if status and tracking and status not in STATUSES:
            print(story, "check status:", status)
        pending = [key for key, state in tasks if state != "Done"]
        if not tasks:
            print(story, "no WBS links")
        if status == "Done" and (pending or not evidence):
            print(story, "review completion evidence and pending work")
        if tasks and (not pending or len(pending) < len(tasks) or status == "Blocked"):
            print(story, priority, status, "pending:", ", ".join(pending) or "none; verify criteria")
    print(f"Checked {story_count} stories against {sum(c.total() for c in counts.values())} tasks")
    for ref, tasks in links.items():
        print("Unknown story", ref, tasks)


if __name__ == "__main__":
    audit()
