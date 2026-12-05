import json
from datetime import date, timedelta
from pathlib import Path

DATA_FILE = Path("habits.json")


def load_habits() -> dict:
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_habits(habits: dict) -> None:
    DATA_FILE.write_text(
        json.dumps(habits, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def add_habit(name: str, target_per_week: int = 7) -> None:
    habits = load_habits()
    if name in habits:
        print(f"Привычка «{name}» уже существует.")
        return
    habits[name] = {"target_per_week": target_per_week, "completed_dates": []}
    save_habits(habits)
    print(f"Добавлена привычка: {name}")


def check_in(name: str, log_date: date | None = None) -> None:
    habits = load_habits()
    if name not in habits:
        print(f"Привычка «{name}» не найдена.")
        return
    day_str = (log_date or date.today()).isoformat()
    dates = habits[name]["completed_dates"]
    if day_str not in dates:
        dates.append(day_str)
        dates.sort()
        save_habits(habits)
    print(f"Отмечено [{day_str}]: {name} (серия: {get_streak(name)} дн.)")


def get_streak(name: str) -> int:
    habits = load_habits()
    completed = set(habits.get(name, {}).get("completed_dates", []))
    streak = 0
    cursor = date.today()
    while cursor.isoformat() in completed:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


if __name__ == "__main__":
    add_habit("Code 1 hour daily")
    check_in("Code 1 hour daily")
