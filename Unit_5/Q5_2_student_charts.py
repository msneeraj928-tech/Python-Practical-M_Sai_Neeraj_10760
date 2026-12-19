# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.2 - Multi-Chart Student Performance Report

import os

import matplotlib
matplotlib.use("Agg")  # save charts to files without needing a display window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Python", "Mathematics", "DBMS", "Networks", "English"]
GRADE_ORDER = ["A", "B", "C", "D", "F"]
GRADE_COLORS = {"A": "#2e7d32", "B": "#66bb6a", "C": "#fbc02d", "D": "#fb8c00", "F": "#e53935"}
NAMES = [
    "Aarav", "Diya", "Kabir", "Meera", "Rohan", "Sneha", "Isha", "Yash", "Tanvi", "Harsh",
    "Nisha", "Varun", "Pooja", "Aditya", "Riya", "Karan", "Anjali", "Mohit", "Simran", "Dev",
    "Naina", "Arnav", "Kavya", "Rahul", "Ananya",
]


def build_dataframe():
    rng = np.random.default_rng(42)  # fixed seed -> same data every run
    ability = rng.normal(loc=68, scale=16, size=(len(NAMES), 1))            # overall level of each student
    noise = rng.normal(loc=0, scale=8, size=(len(NAMES), len(SUBJECTS)))     # subject-wise variation
    marks = (ability + noise).clip(25, 100).round().astype(int)
    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Student", NAMES)
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100
    df["Grade"] = pd.cut(
        df["Percentage"], bins=[0, 40, 60, 75, 90, 100.01],
        labels=["F", "D", "C", "B", "A"], right=False,
    )
    return df


def save(fig, filename):
    path = os.path.join(BASE_DIR, filename)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {filename}")


def bar_chart(df):
    averages = df[SUBJECTS].mean()
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for subject, avg, color in zip(SUBJECTS, averages, colors):
        bar = ax.bar(subject, avg, color=color, edgecolor="black", label=subject)
        ax.bar_label(bar, fmt="%.1f", padding=3, fontweight="bold",
                     bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.axhline(averages.mean(), color="black", linestyle="--", linewidth=1.2,
               label=f"Overall average ({averages.mean():.1f})")
    ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average Marks (out of 100)")
    ax.set_ylim(0, 115)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    ax.legend(title="Subjects", loc="upper center", ncol=3, fontsize=8)
    save(fig, "bar_subject_averages.png")


def pie_chart(df):
    counts = df["Grade"].value_counts().reindex(GRADE_ORDER).fillna(0).astype(int)
    counts = counts[counts > 0]  # skip grades nobody got
    explode = [0.12 if grade == counts.idxmax() else 0 for grade in counts.index]  # top slice
    fig, ax = plt.subplots(figsize=(7, 7))
    _, _, percent_labels = ax.pie(
        counts, labels=[f"Grade {g}" for g in counts.index], explode=explode,
        colors=[GRADE_COLORS[g] for g in counts.index], autopct="%1.1f%%",
        startangle=90, shadow=True, wedgeprops={"edgecolor": "white"},
    )
    for label in percent_labels:
        label.set_color("white")
        label.set_fontweight("bold")
    ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
    ax.legend([f"{g}: {n} student{'s' if n != 1 else ''}" for g, n in counts.items()], title="Grades",
              loc="lower right", bbox_to_anchor=(1.15, 0))
    save(fig, "pie_grade_distribution.png")


def histogram(df):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.hist(df["Percentage"], bins=8, color="#42a5f5", edgecolor="black", alpha=0.85,
            label="Number of students")
    mean = df["Percentage"].mean()
    ax.axvline(mean, color="red", linestyle="--", linewidth=2, label=f"Mean = {mean:.1f}%")
    ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    ax.legend()
    save(fig, "hist_percentage_distribution.png")


def main():
    df = build_dataframe()
    df.to_csv(os.path.join(BASE_DIR, "student_scores.csv"), index=False)
    pd.set_option("display.width", 130)
    print(df.round(2).to_string(index=False))
    print("\nSubject averages:")
    print(df[SUBJECTS].mean().round(2))
    print("\nGrade counts:")
    print(df["Grade"].value_counts().reindex(GRADE_ORDER))
    print()
    bar_chart(df)
    pie_chart(df)
    histogram(df)


if __name__ == "__main__":
    main()
