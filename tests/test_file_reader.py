from file_reader import read_log_file


def test_read_log_file(tmp_path):
    log_file = tmp_path / "test.log"

    log_file.write_text("INFO Start\nERROR Fail\nWARNING Warn\n", encoding="utf-8")

    lines = read_log_file(log_file)

    assert len(lines) == 3
    assert lines[0].startswith("INFO")
    assert lines[1].startswith("ERROR")
