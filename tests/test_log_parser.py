from log_parser import parse_log_lines


def test_parse_log_lines_regex_formats():
    lines = [
        "[ERROR] Something broke\n",
        "2025-01-01 INFO Started\n",
        "WARNING: Careful\n",
    ]

    result = parse_log_lines(lines)

    assert result["ERROR"] == 1
    assert result["INFO"] == 1
    assert result["WARNING"] == 1
