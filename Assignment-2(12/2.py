# ============================================================
#  Assignment  : Smart Input Program
#  Date        : 12/02/2026
#  Description : Takes name, age, hobby and prints a
#                personalized message with age categorization
# ============================================================

def categorize_age(age):
    """Return an age category and a matching emoji label."""
    if age <= 12:
        return "Child", "🧒"
    elif age <= 17:
        return "Teenager", "🧑"
    elif age <= 25:
        return "Young Adult", "🙋"
    elif age <= 59:
        return "Adult", "👨"
    else:
        return "Senior", "🧓"


def get_age_message(category):
    """Return a life-stage specific line for the message."""
    messages = {
        "Child"      : "Keep exploring and learning every day!",
        "Teenager"   : "These are exciting years — dream big!",
        "Young Adult": "The world is full of opportunities for you!",
        "Adult"      : "Your experience and drive can achieve anything!",
        "Senior"     : "Your wisdom is an inspiration to everyone around you!",
    }
    return messages[category]


def print_banner(text):
    """Print a simple decorative banner."""
    line = "=" * 50
    print(line)
    print(f"  {text}")
    print(line)


def main():
    print_banner("Welcome to the Smart Input Program 🌟")
    print()

    # ── Collect inputs ──────────────────────────────────────
    name  = input("  Enter your name  : ").strip()

    while True:
        try:
            age = int(input("  Enter your age   : ").strip())
            if age < 0 or age > 120:
                print("  ⚠️  Please enter a realistic age (0–120).")
            else:
                break
        except ValueError:
            print("  ⚠️  Age must be a whole number. Try again.")

    hobby = input("  Enter your hobby : ").strip()

    # ── Process ─────────────────────────────────────────────
    category, emoji = categorize_age(age)
    stage_message   = get_age_message(category)

    # ── Output ──────────────────────────────────────────────
    print()
    print_banner("Personalized Message 💌")
    print()
    print(f"  Hello, {name}! 👋")
    print()
    print(f"  At {age} years old, you are classified as a")
    print(f"  {emoji}  {category}.")
    print()
    print(f"  {stage_message}")
    print()
    print(f"  It's awesome that you love {hobby}!")

    # Hobby-specific encouragement
    creative_hobbies = ["drawing", "painting", "writing", "music", "singing",
                        "dancing", "photography", "crafting"]
    active_hobbies   = ["cricket", "football", "basketball", "swimming",
                        "cycling", "gym", "yoga", "running", "badminton"]

    hobby_lower = hobby.lower()
    if any(h in hobby_lower for h in creative_hobbies):
        print(f"  Creative hobbies like {hobby} are great for the mind. 🎨")
    elif any(h in hobby_lower for h in active_hobbies):
        print(f"  Staying active with {hobby} keeps you fit and healthy. 💪")
    else:
        print(f"  Hobbies like {hobby} make life more colourful. 🌈")

    print()


# ── Entry point ─────────────────────────────────────────────
if __name__ == "__main__":
    main()