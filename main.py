import argparse
import os
import glob
import csv
import json
from openai import OpenAI

client = OpenAI()

parser = argparse.ArgumentParser(description="Log Analyzer with AI Summary")

parser.add_argument("logfiles", help="Log files path (e.g. logs/*.log)")
parser.add_argument("--verbose", action="store_true")
parser.add_argument("--errors-only", action="store_true")
parser.add_argument("--export-errors", action="store_true")
parser.add_argument("--export-csv", action="store_true")
parser.add_argument("--export-json", action="store_true")
parser.add_argument("--ai-summary", action="store_true", help="Generate AI summary")

args = parser.parse_args()

files = glob.glob(args.logfiles)
if not files:
    print("No log files found.")
    exit(1)

os.makedirs("logs", exist_ok=True)
summary_data = []

for path in files:
    info = warning = error = 0
    error_lines = []

    with open(path) as f:
        for line in f:
            if "ERROR" in line:
                error += 1
                error_lines.append(line)
            elif "WARNING" in line:
                warning += 1
            elif "INFO" in line:
                info += 1

    total = info + warning + error
    name = os.path.basename(path)

    summary_data.append(
        {"file": name, "info": info, "warning": warning, "error": error, "total": total}
    )

    print(f"\n{name}")
    print("INFO:", info)
    print("WARNING:", warning)
    print("ERROR:", error)

# --- AI SUMMARY ---
if args.ai_summary:
    prompt = (
        "You are a senior DevOps engineer. "
        "Analyze the following log summary and provide a short, clear explanation "
        "of potential issues and recommendations:\n\n"
        f"{json.dumps(summary_data, indent=2)}"
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You analyze application logs."},
            {"role": "user", "content": prompt},
        ],
    )

    print("\n🧠 AI SUMMARY")
    print(response.choices[0].message.content)

# --- EXPORTS ---
if args.export_csv:
    with open("logs/report.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=summary_data[0].keys())
        writer.writeheader()
        writer.writerows(summary_data)

if args.export_json:
    with open("logs/report.json", "w") as f:
        json.dump(summary_data, f, indent=4)
