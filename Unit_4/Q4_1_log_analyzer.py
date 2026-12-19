# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 4 - File Handling & Introduction to NumPy
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import os
from collections import Counter
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "server.log")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")
AUDIT_FILE = os.path.join(BASE_DIR, "audit.txt")

# (severity, message) pairs used to generate the sample log
SAMPLE_EVENTS = [
    ("INFO", "Server started on port 8080"),
    ("INFO", "User login successful for user admin"),
    ("INFO", "Request processed in 120 ms"),
    ("WARNING", "Disk usage high on volume data"),
    ("INFO", "User login successful for user guest"),
    ("ERROR", "Database connection timeout after 30 seconds"),
    ("INFO", "Request processed in 95 ms"),
    ("WARNING", "Memory usage above threshold"),
    ("ERROR", "Failed to write session data to disk"),
    ("INFO", "Cache refreshed successfully"),
    ("INFO", "User logout successful for user guest"),
    ("WARNING", "Slow request detected on endpoint orders"),
    ("ERROR", "Database connection timeout after 30 seconds"),
    ("INFO", "Request processed in 210 ms"),
    ("INFO", "Backup job completed successfully"),
    ("WARNING", "Disk usage high on volume logs"),
    ("INFO", "User login successful for user admin"),
    ("ERROR", "Unhandled exception in payment service"),
    ("INFO", "Request processed in 88 ms"),
    ("WARNING", "Certificate expires in 10 days"),
    ("INFO", "Health check passed"),
    ("ERROR", "Failed to write session data to disk"),
    ("INFO", "Configuration reloaded successfully"),
    ("INFO", "Server shutdown requested by admin"),
]
STOP_WORDS = {"the", "for", "and", "from", "after", "above", "on", "to", "in", "by"}


def generate_log():
    """Create server.log (write mode 'w')."""
    moment = datetime(2026, 12, 18, 8, 0, 0)
    with open(LOG_FILE, "w", encoding="utf-8") as log:
        for index, (level, message) in enumerate(SAMPLE_EVENTS):
            log.write(f"{moment:%Y-%m-%d %H:%M:%S} {level} {message}\n")
            moment += timedelta(minutes=7 + (index % 5) * 3)
    print(f"Generated {LOG_FILE} with {len(SAMPLE_EVENTS)} lines.")


def analyse_log():
    """Parse server.log (read mode 'r') and return the statistics."""
    lines = words = chars = 0
    levels = Counter()
    message_words = Counter()
    with open(LOG_FILE, "r", encoding="utf-8") as log:
        for line in log:
            lines += 1
            chars += len(line)           # includes the newline character
            words += len(line.split())
            parts = line.split(maxsplit=3)  # date, time, level, message
            levels[parts[2]] += 1
            for token in parts[3].lower().split():
                token = token.strip(".,:;()")
                if token.isalpha() and len(token) > 2 and token not in STOP_WORDS:
                    message_words[token] += 1
    return lines, words, chars, levels, message_words.most_common(5)


def write_report(lines, words, chars, levels, top_words):
    """Write the formatted report (write mode 'w')."""
    with open(REPORT_FILE, "w", encoding="utf-8") as report:
        report.write("=" * 44 + "\n")
        report.write("          SERVER LOG ANALYSIS REPORT\n")
        report.write("=" * 44 + "\n")
        report.write(f"Total lines      : {lines}\n")
        report.write(f"Total words      : {words}\n")
        report.write(f"Total characters : {chars} (including newlines)\n\n")
        report.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            report.write(f"  {level:<8}: {levels[level]}\n")
        report.write("\nTop 5 most frequent words (message text):\n")
        for rank, (word, count) in enumerate(top_words, start=1):
            report.write(f"  {rank}. {word:<12} {count}\n")


def append_audit(lines):
    """Append an execution timestamp (append mode 'a')."""
    with open(AUDIT_FILE, "a", encoding="utf-8") as audit:
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        audit.write(f"[{stamp}] Log analysis executed on server.log ({lines} lines)\n")


def main():
    generate_log()
    lines, words, chars, levels, top_words = analyse_log()
    write_report(lines, words, chars, levels, top_words)
    append_audit(lines)

    with open(REPORT_FILE, "r", encoding="utf-8") as report:
        print("\n" + report.read())
    print(f"Report saved to {REPORT_FILE}")
    print(f"Audit entry appended to {AUDIT_FILE}")


if __name__ == "__main__":
    main()
