import argparse
from glob import glob
from log_parser import parse_log_lines
from file_reader import read_log_file
from openai import OpenAI


def main():
    parser = argparse.ArgumentParser(description="AI Log Analyzer")
    parser.add_argument("files", help="Log files (supports wildcards)")
    parser.add_argument("--ai-summary", action="store_true", help="Generate AI summary")

    args = parser.parse_args()

    files = glob(args.files)
    if not files:
        print("No log files found.")
        return

    aggregated_counts = {}

    for path in files:
        lines = read_log_file(path)
        counts = parse_log_lines(lines)
        print(path)
        for level, count in counts.items():
            print(f"{level}: {count}")

        for k, v in counts.items():
            aggregated_counts[k] = aggregated_counts.get(k, 0) + v

    if args.ai_summary:
        client = OpenAI()
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You summarize log statistics."},
                {"role": "user", "content": str(aggregated_counts)},
            ],
        )
        print("\nAI SUMMARY:")
        print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
