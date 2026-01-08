import os
import sys
import time

import numpy as np
import matplotlib.pyplot as plt

DATA_DIR = "data"
FILE_PATH = os.path.join(DATA_DIR, "tasks.txt")


def ensure_storage():
    """Ensure data folder and tasks file exist."""
    if not os.path.exists(DATA_DIR):
        os.mkdir(DATA_DIR)

    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w", encoding="utf-8") as f:
            pass


def load_lines():
    """Load raw task lines from file."""
    ensure_storage()
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines() if line.strip()]


def append_task(text: str):
    """Append a single task with timestamp."""
    ensure_storage()
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(FILE_PATH, "a", encoding="utf-8") as f:
        f.write(f"{ts} | {text}\n")
    print("Task added.")


def list_tasks():
    lines = load_lines()
    if not lines:
        print("No tasks yet.")
        return

    for i, line in enumerate(lines, 1):
        # line: "YYYY-MM-DD HH:MM:SS | task text"
        print(f"{i}. {line}")


def stats_tasks():
    lines = load_lines()
    total = int(np.sum(np.ones(len(lines), dtype=int)))
    print("Total tasks:", total)

    # optional: how many were created today (simple example)
    today = time.strftime("%Y-%m-%d")
    created_today = sum(1 for ln in lines if ln.startswith(today))
    print("Tasks created today:", created_today)


def plot_tasks():
    lines = load_lines()
    total = len(lines)

    # bar plot: total + today
    today = time.strftime("%Y-%m-%d")
    created_today = sum(1 for ln in lines if ln.startswith(today))

    x = np.array(["Total", "Today"])
    y = np.array([total, created_today], dtype=int)

    plt.figure()
    plt.bar(x, y)
    plt.title("To-Do Tasks Stats")
    plt.ylabel("Count")
    plt.show()


def clear_tasks():
    ensure_storage()
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        pass
    print("All tasks cleared.")


def print_usage():
    print("Usage:")
    print('  python Main.py add "task text"')
    print("  python Main.py list")
    print("  python Main.py stats")
    print("  python Main.py plot")
    print("  python Main.py clear")


def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print('Error: please provide task text. Example: python Main.py add "study english"')
            return
        task_text = " ".join(sys.argv[2:]).strip()
        if not task_text:
            print("Error: empty task text.")
            return
        append_task(task_text)

    elif command == "list":
        list_tasks()

    elif command == "stats":
        stats_tasks()

    elif command == "plot":
        plot_tasks()

    elif command == "clear":
        clear_tasks()

    else:
        print("Unknown command:", command)
        print_usage()


if __name__ == "__main__":
    main()
