import argparse
import os
import glob

parser = argparse.ArgumentParser(description="Simple Log Analyzer")

parser.add_argument(
    "logfiles", help="Path to the log file(s), can use wildcards e.g., logs/*.log"
)
parser.add_argument("--verbose", action="store_true", help="Detailed output")
parser.add_argument("--errors-only", action="store_true", help="Show only ERROR count")
parser.add_argument(
    "--export-errors",
    action="store_true",
    help="Export ERROR lines into a separate file in the logs folder",
)

args = parser.parse_args()

# glob segítségével kezeljük a wildcardokat
file_list = glob.glob(args.logfiles)
if not file_list:
    print("No files found for pattern:", args.logfiles)
    exit(1)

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

    print(f"\nLog summary for: {log_file_path}")
    if args.errors_only:
        print("ERROR:", error_count)
    elif args.verbose:
        print("INFO:", info_count)
        print("WARNING:", warning_count)
        print("ERROR:", error_count)
        print("TOTAL:", info_count + warning_count + error_count)
    else:
        print("INFO:", info_count)
        print("WARNING:", warning_count)
        print("ERROR:", error_count)

    # --- ERROR EXPORT ---
    if args.export_errors and error_lines:
        # output a logs/ mappába
        logs_folder = "logs"
        os.makedirs(logs_folder, exist_ok=True)

        base_name = os.path.basename(log_file_path)
        output_file = os.path.join(logs_folder, f"errors_{base_name}")

        with open(output_file, "w") as out:
            out.writelines(error_lines)

        print(f"ERROR lines exported to: {output_file}")
