"""
  Student Finance & Study Tracker
  A CLI app covering all core Python beginner concepts
"""

import json
import os

# ── CONSTANTS (tuple → immutable, can't be changed by accident) ──────────────
DIFFICULTY_LABELS = ("Very Easy", "Easy", "Medium", "Hard", "Very Hard")  # tuple
DAILY_GOAL_HOURS  = 4   # int  — target study hours per day
DATA_FILE         = "student_data.json"


# ── DATA STORE
# dict containing every other data type
student_data: dict = {
    "name":     "",          # str
    "sessions": [],          # list of tuples  → (subject, hours, difficulty)
    "expenses": [],          # list of dicts   → {"item": ..., "cost": ...}
    "subjects": [],          # list acting as a set (serialised as list for JSON)
}


#  HELPER / UTILITY FUNCTIONS

def separator(char: str = "─", width: int = 52) -> None:
    """Print a decorative separator line."""
    print(char * width)


def get_subjects_set() -> set:
    """Return unique subjects as a proper Python set."""
    return set(student_data["subjects"])   # set  — unique subjects


def normalise_subject(raw: str) -> str:
    """
    String tricks — strip whitespace, lowercase, replace spaces with underscore.
    Demonstrates: .strip()  .lower()  .replace()
    """
    return raw.strip().lower().replace(" ", "_")


def display_subject(name: str) -> str:
    """
    Make subject name pretty for display.
    Demonstrates: .replace()  .upper()  .capitalize()  .join()  .split()
    """
    words = name.replace("_", " ").split()          # .split()
    return " ".join(word.capitalize() for word in words)  # .join()


def save_data() -> None:
    """Save student_data dict to a JSON file (bonus: file saving)."""
    with open(DATA_FILE, "w") as f:
        json.dump(student_data, f, indent=2)
    print("  ✔  Data saved.")


def load_data() -> None:
    """Load previously saved data from JSON file."""
    global student_data
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            loaded = json.load(f)
        # Sessions were stored as lists (JSON has no tuples); convert back
        loaded["sessions"] = [tuple(s) for s in loaded["sessions"]]
        student_data.update(loaded)
        print(f"  ✔  Welcome back, {student_data['name']}!")
    else:
        student_data["name"] = input("  Enter your name: ").strip().title()
        save_data()


#  FEATURE 1 — ADD STUDY SESSION

def add_session() -> None:
    """
    Record a study session.
    Data types used : str, float, int, bool, tuple, list, set
    Operators used  : >=  and  not
    """
    separator()
    print("  📚  ADD STUDY SESSION")
    separator()

    # ── string input & normalisation
    raw_subject = input("  Subject name : ")
    subject: str = normalise_subject(raw_subject)          # str  + string tricks

    if not subject:                                        # bool check on empty str
        print("  ✖  Subject name cannot be empty.")
        return

    # ── float input with exception handling
    try:
        hours: float = float(input("  Hours studied : "))  # float
        if hours <= 0:
            print("  ✖  Hours must be positive.")
            return
    except ValueError:                                      # exception handling
        print("  ✖  Invalid number. Please enter digits (e.g. 2.5).")
        return

    # ── int input with isinstance check
    try:
        difficulty: int = int(input("  Difficulty (1–5): "))  # int
        if not isinstance(difficulty, int) or not (1 <= difficulty <= 5):
            print("  ✖  Difficulty must be an integer between 1 and 5.")
            return
    except ValueError:
        print("  ✖  Please enter a whole number from 1 to 5.")
        return

    # ── store session as a tuple inside the list
    session: tuple = (subject, hours, difficulty)          # tuple
    student_data["sessions"].append(session)               # list.append()

    # ── update unique subjects (set behaviour)
    subjects_set: set = get_subjects_set()
    subjects_set.add(subject)                              # set.add()
    student_data["subjects"] = list(subjects_set)         # store back as list

    # ── arithmetic operators showcase
    minutes: int     = int(hours * 60)                     # *  → hours to minutes
    remainder: int   = int(hours) % 3                      # %  → remainder
    productivity     = difficulty ** 2                     # ** → square
    weekly_avg       = hours // 7                          # // → floor division

    # ── boolean logic
    goal_achieved: bool = hours >= DAILY_GOAL_HOURS        # bool  + comparison
    is_hard_session: bool = hours >= 3 and difficulty >= 3 # and
    needs_break: bool = hours > 5 or difficulty == 5       # or

    # ── ternary operator
    status: str = "🟢 Great session!" if hours > 3 else "🟡 Needs more time"

    # ── f-string output
    print()
    print(f"  Subject      : {display_subject(subject).upper()}")   # .upper()
    print(f"  Hours        : {hours}  ({minutes} minutes)")
    print(f"  Difficulty   : {DIFFICULTY_LABELS[difficulty - 1]}")  # tuple indexing
    print(f"  Goal reached : {goal_achieved}")
    print(f"  Status       : {status}")
    print()
    print(f"  [Math quirks]")
    print(f"    hours % 3        = {remainder}   (remainder)")
    print(f"    difficulty ** 2  = {productivity}   (productivity score)")
    print(f"    hours // 7       = {weekly_avg}   (floor-div weekly avg)")
    print(f"    Hard session?    = {is_hard_session}  (hours≥3 AND diff≥3)")
    print(f"    Needs a break?   = {needs_break}  (hours>5 OR diff=5)")

    save_data()



#  FEATURE 2 — ADD EXPENSE

def add_expense() -> None:
    """
    Record a pocket-money expense.
    Data types: str, float, dict, list
    Operators : +  (cumulative total shown in stats)
    """
    separator()
    print("  💸  ADD EXPENSE")
    separator()

    item: str = input("  Item name : ").strip()            # str  + .strip()
    if not item:
        print("  ✖  Item name cannot be empty.")
        return

    try:
        cost: float = float(input("  Cost (₹)  : "))      # float
        if cost < 0:
            print("  ✖  Cost cannot be negative.")
            return
    except ValueError:
        print("  ✖  Please enter a valid number (e.g. 40.5).")
        return

    expense: dict = {"item": item, "cost": cost}           # dict
    student_data["expenses"].append(expense)               # list.append()

    # type() demo
    print(f"\n  Stored  → item type: {type(item).__name__}, "
          f"cost type: {type(cost).__name__}")
    print(f"  ✔  Added ₹{cost:.2f} for '{item}'")

    save_data()


#  FEATURE 3 — SHOW STATISTICS

def show_stats() -> None:
    """
    Display all tracked statistics.
    Demonstrates: enumerate, zip, list comprehension, sum, division-by-zero guard
    """
    separator("═")
    print(f"  📊  STATISTICS FOR {student_data['name'].upper()}")
    separator("═")

    sessions: list = student_data["sessions"]
    expenses: list = student_data["expenses"]

    # ── guard: edge case — no data yet
    if not sessions:                                       # bool on empty list
        print("  No study sessions recorded yet.")
    else:
        # ── unpack tuples in loop
        hours_list       = [s[1] for s in sessions]        # list comprehension
        difficulty_list  = [s[2] for s in sessions]        # list comprehension

        total_hours: float = sum(hours_list)               # +  (via sum)
        total_minutes: int = int(total_hours * 60)         # *
        session_count: int = len(sessions)

        # ── division (guarded against zero)
        avg_hours: float      = total_hours / session_count         # /
        avg_difficulty: float = sum(difficulty_list) / session_count

        remaining: float = DAILY_GOAL_HOURS - avg_hours             # -
        goal_met: bool   = avg_hours >= DAILY_GOAL_HOURS

        print(f"\n  ── Study Summary ──────────────────────────────")
        print(f"  Sessions logged  : {session_count}")
        print(f"  Total hours      : {total_hours:.1f} h  ({total_minutes} min)")
        print(f"  Avg hours/session: {avg_hours:.2f} h")
        print(f"  Avg difficulty   : {avg_difficulty:.1f}")
        print(f"  Hours from goal  : {abs(remaining):.1f} h "
              f"({'above' if goal_met else 'below'} target)")
        print(f"  Daily goal met   : {goal_met}")

        # ── enumerate — list all sessions with index
        print(f"\n  ── All Sessions ───────────────────────────────")
        for i, session in enumerate(sessions, start=1):   # enumerate
            subj, hrs, diff = session                      # tuple unpacking
            mins = int(hrs * 60)
            label = DIFFICULTY_LABELS[diff - 1]
            status = "✔" if hrs >= DAILY_GOAL_HOURS else "✖"
            print(f"  {i:>2}. {status} {display_subject(subj):<18} "
                  f"{hrs:>4.1f}h  ({mins}min)  [{label}]")

        # ── list comprehension — filter long sessions
        long_sessions = [s for s in sessions if s[1] > 2]  # list comprehension
        print(f"\n  Sessions longer than 2h : {len(long_sessions)}")

        # ── set — unique subjects
        subjects_set: set = get_subjects_set()
        print(f"  Unique subjects studied : {len(subjects_set)}")
        for subj in subjects_set:
            print(f"    • {display_subject(subj)}")

        # ── zip — pair subjects with their total hours
        print(f"\n  ── Hours by Subject (via zip) ─────────────────")
        subj_list = [s[0] for s in sessions]
        hrs_list  = [s[1] for s in sessions]
        seen = {}
        for subj, hrs in zip(subj_list, hrs_list):        # zip
            seen[subj] = seen.get(subj, 0) + hrs
        for subj, total in seen.items():
            print(f"    {display_subject(subj):<20} {total:.1f} h")

    # ── expense stats
    if not expenses:
        print("\n  No expenses recorded yet.")
    else:
        total_expense: float = 0.0
        print(f"\n  ── Expense Log ────────────────────────────────")
        for i, exp in enumerate(expenses, start=1):        # enumerate
            total_expense += exp["cost"]                   # +=  accumulator
            print(f"  {i:>2}. {exp['item']:<22} ₹{exp['cost']:>7.2f}")

        avg_expense = total_expense / len(expenses)        # /
        print(f"  {'─'*40}")
        print(f"  {'Total':<22} ₹{total_expense:>7.2f}")
        print(f"  {'Average per item':<22} ₹{avg_expense:>7.2f}")

        # ternary operator
        budget_status = "within budget 🟢" if total_expense < 500 else "over budget 🔴"
        print(f"  Budget status : {budget_status}")

    separator("═")


#  FEATURE 4 — VIEW SUBJECTS

def view_subjects() -> None:
    """Show all unique subjects using set operations."""
    separator()
    print("  🎓  SUBJECTS STUDIED")
    separator()
    subjects: set = get_subjects_set()                     # set
    if not subjects:
        print("  No subjects yet.")
        return
    for subj in sorted(subjects):                         # sorted set
        print(f"  • {display_subject(subj)}")
    # join demo
    pretty = ", ".join(display_subject(s) for s in sorted(subjects))  # .join()
    print(f"\n  All subjects: {pretty}")


#  MAIN MENU

def print_menu() -> None:
    separator()
    print(f"  🎒  Student Tracker  |  {student_data['name']}")
    separator()
    print("  1  Add study session")
    print("  2  Add expense")
    print("  3  Show statistics")
    print("  4  View subjects")
    print("  5  Exit")
    separator()


def main() -> None:
    """Entry point — main loop."""
    print("\n" + "═" * 52)
    print("  STUDENT FINANCE & STUDY TRACKER")
    print("═" * 52)
    load_data()

    while True:                                            # while True loop
        print_menu()
        choice: str = input("  Choose (1–5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            show_stats()
        elif choice == "4":
            view_subjects()
        elif choice == "5":
            print("\n  👋  Goodbye! Keep studying hard.\n")
            break
        else:
            print("  ✖  Invalid choice. Enter a number from 1 to 5.")

        input("\n  Press Enter to continue…")
        print()


# ── entry point guard
if __name__ == "__main__":
    main()
