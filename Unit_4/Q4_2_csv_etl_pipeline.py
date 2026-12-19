# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 4 - File Handling & Introduction to NumPy
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import html
import json
import os
import statistics
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students.csv")
JSON_FILE = os.path.join(BASE_DIR, "students_filtered.json")
XML_FILE = os.path.join(BASE_DIR, "students_filtered.xml")
HTML_FILE = os.path.join(BASE_DIR, "students_report.html")
THRESHOLD = 60  # keep students scoring at least this much

RECORDS = [
    ("S01", "Aarav Sharma", "CSE", 88, "Pass"),
    ("S02", "Diya Verma", "CSE", 94, "Pass"),
    ("S03", "Kabir Singh", "ECE", 52, "Pass"),
    ("S04", "Meera Nair", "ECE", 71, "Pass"),
    ("S05", "Rohan Das", "ME", 35, "Fail"),
    ("S06", "Sneha Patel", "ME", 77, "Pass"),
    ("S07", "Isha Kapoor", "CSE", 63, "Pass"),
    ("S08", "Yash Mishra", "CE", 58, "Pass"),
    ("S09", "Tanvi Joshi", "CE", 82, "Pass"),
    ("S10", "Harsh Vyas", "ECE", 29, "Fail"),
    ("S11", "Nisha Rao", "ME", 66, "Pass"),
    ("S12", "Varun Iyer", "CSE", 91, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(RECORDS)
    print(f"Created {CSV_FILE} with {len(RECORDS)} records.")


def read_csv():
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["Score"] = int(row["Score"])  # CSV values are strings
    return rows


def summarise(rows):
    """Overall and per-branch statistics."""
    scores = [r["Score"] for r in rows]
    overall = {
        "count": len(scores),
        "mean": round(statistics.mean(scores), 2),
        "min": min(scores),
        "max": max(scores),
    }
    groups = {}
    for row in rows:
        groups.setdefault(row["Branch"], []).append(row["Score"])
    by_branch = {
        branch: {
            "count": len(vals),
            "mean": round(statistics.mean(vals), 2),
            "min": min(vals),
            "max": max(vals),
        }
        for branch, vals in sorted(groups.items())
    }
    return overall, by_branch


def export_json(filtered, overall, by_branch):
    payload = {
        "threshold": THRESHOLD,
        "summary_all_students": overall,
        "summary_by_branch": by_branch,
        "records": filtered,
    }
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def export_xml(filtered, overall, by_branch):
    root = ET.Element("students", threshold=str(THRESHOLD))
    summary = ET.SubElement(root, "summary")
    for key, value in overall.items():
        ET.SubElement(summary, key).text = str(value)
    branches = ET.SubElement(root, "branches")
    for branch, stats in by_branch.items():
        node = ET.SubElement(branches, "branch", name=branch)
        for key, value in stats.items():
            ET.SubElement(node, key).text = str(value)
    for row in filtered:
        student = ET.SubElement(root, "student", id=row["ID"])
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(student, key.lower()).text = str(row[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(filtered, overall, by_branch):
    def table(header, body_rows):
        head = "".join(f"<th>{html.escape(h)}</th>" for h in header)
        body = "".join(
            "<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>"
            for r in body_rows
        )
        return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"

    branch_rows = [[b, s["count"], s["mean"], s["min"], s["max"]] for b, s in by_branch.items()]
    record_rows = [[r["ID"], r["Name"], r["Branch"], r["Score"], r["Status"]] for r in filtered]
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; color: #222; }}
  h1 {{ color: #1f4e79; }}
  table {{ border-collapse: collapse; width: 100%; max-width: 760px; margin-bottom: 30px; background: #fff; }}
  th {{ background: #1f4e79; color: #fff; padding: 10px; text-align: left; }}
  td {{ padding: 8px 10px; border-bottom: 1px solid #ddd; }}
  tr:nth-child(even) td {{ background: #eef3f8; }}
</style>
</head>
<body>
<h1>Student Performance Report</h1>
<p>All students: {overall['count']} | Mean: {overall['mean']} | Min: {overall['min']} | Max: {overall['max']}</p>
<h2>Branch Summary</h2>
{table(["Branch", "Count", "Mean", "Min", "Max"], branch_rows)}
<h2>Students with Score &ge; {THRESHOLD}</h2>
{table(["ID", "Name", "Branch", "Score", "Status"], record_rows)}
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(page)


def main():
    create_csv()
    rows = read_csv()
    overall, by_branch = summarise(rows)
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]

    print(f"\nOverall: {overall}")
    for branch, stats in by_branch.items():
        print(f"  {branch:<4}: {stats}")
    print(f"\nRecords with Score >= {THRESHOLD}: {len(filtered)} of {len(rows)}")

    export_json(filtered, overall, by_branch)
    export_xml(filtered, overall, by_branch)
    export_html(filtered, overall, by_branch)
    print("\nExported:")
    for path in (JSON_FILE, XML_FILE, HTML_FILE):
        print("  ", os.path.basename(path))


if __name__ == "__main__":
    main()
