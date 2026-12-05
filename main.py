import json
import os
import urllib.request
from habits import add_habit, check_in, get_streak, load_habits


def list_habits() -> None:
    habits = load_habits()
    if not habits:
        print("\nNo habits tracked yet. Add your first habit!")
        return

    print("\n--- Current Habits ---")
    for name, data in habits.items():
        streak = get_streak(name)
        total = len(data.get("completed_dates", []))
        target = data.get("target_per_week", 7)
        print(f"• {name} | Streak: {streak}d | Total check-ins: {total} | Target: {target}/week")


def get_grok_review() -> None:
    habits = load_habits()
    if not habits:
        print("\nTrack a few habits first so Grok has data to analyze.")
        return

    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        print("\n[AI Coach] Set XAI_API_KEY in your environment to enable live Grok insights.")
        print("Preview tip: Focus on protecting your active streaks even on busy days.")
        return

    prompt = (
        "You are a concise, practical habit accountability coach. "
        "Review this user's habit JSON data and give 3 actionable bullet points:\n"
        f"{json.dumps(habits, ensure_ascii=False)}"
    )

    req = urllib.request.Request(
        "https://api.x.ai/v1/chat/completions",
        data=json.dumps({
            "model": "grok-3-mini",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7,
        }).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            advice = result["choices"][0]["message"]["content"]
            print(f"\n--- Grok Accountability Review ---\n{advice}")
    except Exception as e:
        print(f"\nCould not reach xAI API: {e}")


def main() -> None:
    while True:
        print("\n=== six-seven-SaaS | Habit Tracker ===")
        print("1. View habits & streaks")
        print("2. Add a new habit")
        print("3. Check-in for today")
        print("4. Get Grok AI accountability review")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            list_habits()
        elif choice == "2":
            name = input("Habit name: ").strip()
            if name:
                add_habit(name)
        elif choice == "3":
            name = input("Habit name to check-in: ").strip()
            if name:
                check_in(name)
        elif choice == "4":
            get_grok_review()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-5.")


if __name__ == "__main__":
    main()
