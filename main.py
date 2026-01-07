import argparse
import os
import glob
import csv
import json

parser = argparse.ArgumentParser(description="Simple Log Analyzer")

parser.add_argument(
    "logfiles", help="Path to the log file(s), can use wildcards e.g. logs/*.log"
)

parser.add_argument("--verbose", action="store_true", help="Detailed output")
parser.add_argument("--errors-only", action="store_true", help="Show only ERROR count")
parser.add_argument("--export-errors", action="store_true", help="Export ERROR lines")
parser.add_argument("--export-csv", action="store_true", help="Export summary CSV")
parser.add_argument("--export-json", action="store_true", help="Export summary JSON")

args = parser.parse_args()

file_list = glob.glob(args.logfiles)
if not file_list:
    print("No files found for pattern:", args.logfiles)
    exit(1)

logs_folder = "logs"
os.makedirs(logs_folder, exist_ok=True)

summary_data = []

for log_file_path in file_list:
    error_count = 0
    warning_count = 0
    info_count = 0
    error_lines = []

    with open(log_file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1
                error_lines.append(line)
            elif "WARNING" in line:
                warning_count += 1
            elif "INFO" in line:
                info_count += 1

    total = info_count + warning_count + error_count
    base_name = os.path.basename(log_file_path)

    summary_data.append(
        {
            "file": base_name,
            "info": info_count,
            "warning": warning_count,
            "error": error_count,
            "total": total,
        }
    )

    print(f"\nLog summary for: {base_name}")

    if args.errors_only:
        print("ERROR:", error_count)
    elif args.verbose:
        print("INFO:", info_count)
        print("WARNING:", warning_count)
        print("ERROR:", error_count)
        print("TOTAL:", total)
    else:
        print("INFO:", info_count)
        print("WARNING:", warning_count)
        print("ERROR:", error_count)

    # --- ERROR EXPORT ---
    if args.export_errors and error_lines:
        output_file = os.path.join(logs_folder, f"errors_{base_name}")
        with open(output_file, "w") as out:
            out.writelines(error_lines)
        print(f"ERROR lines exported to: {output_file}")

# --- CSV EXPORT ---
if args.export_csv:
    csv_path = os.path.join(logs_folder, "report.csv")
    with open(csv_path, "w", newline="") as csvfile:
        fieldnames = ["file", "info", "warning", "error", "total"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary_data)
    print(f"\nCSV report created: {csv_path}")

# --- JSON EXPORT ---
if args.export_json:
    json_path = os.path.join(logs_folder, "report.json")
    with open(json_path, "w") as jsonfile:
        json.dump(summary_data, jsonfile, indent=4)
    print(f"JSON report created: {json_path}")
