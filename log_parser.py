# log_parser.py

import re
from collections import Counter

LOG_LEVEL_RE = re.compile(r"\b(INFO|WARNING|ERROR)\b", re.IGNORECASE)


def parse_log_lines(lines):
    counts = Counter()

    for raw_line in lines:
        match = LOG_LEVEL_RE.search(raw_line)
        if match:
            level = match.group(1).upper()
            counts[level] += 1

    return counts
