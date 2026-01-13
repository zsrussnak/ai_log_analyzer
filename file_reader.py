# file_reader.py


def read_log_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.readlines()
