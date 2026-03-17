# ============================================================
#  Assignment  : Logic Builder
#  Date        : 17/02/2026
#  Description : Print numbers 1–50 with Fizz/Buzz logic and
#                count occurrences using loops and functions
# ============================================================


def fizzbuzz_label(number):
    """Return the FizzBuzz label for a given number."""
    if number % 15 == 0:
        return "FizzBuzz"
    elif number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    else:
        return str(number)


def print_banner(text):
    """Print a decorative section banner."""
    line = "=" * 52
    print(line)
    print(f"  {text}")
    print(line)


def print_fizzbuzz_table(start, end):
    """
    Print the FizzBuzz sequence from start to end
    and return counts of Fizz, Buzz, FizzBuzz, and plain numbers.
    """
    fizz_count     = 0
    buzz_count     = 0
    fizzbuzz_count = 0
    plain_count    = 0

    print(f"\n  {'No.':<6} {'Label':<12} {'Divisible by'}")
    print(f"  {'-'*6} {'-'*12} {'-'*20}")

    for num in range(start, end + 1):
        label = fizzbuzz_label(num)

        # Build a readable divisibility note
        if label == "FizzBuzz":
            note = "3 and 5"
            fizzbuzz_count += 1
        elif label == "Fizz":
            note = "3"
            fizz_count += 1
        elif label == "Buzz":
            note = "5"
            buzz_count += 1
        else:
            note = "—"
            plain_count += 1

        print(f"  {num:<6} {label:<12} {note}")

    return fizz_count, buzz_count, fizzbuzz_count, plain_count


def print_summary(fizz, buzz, fizzbuzz, plain, total):
    """Print a formatted summary of occurrence counts."""
    print()
    print_banner("Occurrence Summary 📊")
    print()
    print(f"  {'Category':<18} {'Count':<8} {'Visual Bar'}")
    print(f"  {'-'*18} {'-'*8} {'-'*22}")

    categories = [
        ("Fizz  (÷3)",     fizz,     "█"),
        ("Buzz  (÷5)",     buzz,     "█"),
        ("FizzBuzz (÷15)", fizzbuzz, "█"),
        ("Plain numbers",  plain,    "█"),
    ]

    for name, count, block in categories:
        bar = block * count
        print(f"  {name:<18} {count:<8} {bar}")

    print()
    print(f"  {'Total numbers':<18} {total}")
    print()

    # Percentage breakdown
    print(f"  Percentages out of {total}:")
    print(f"    Fizz      → {fizz}/{total}     = {fizz/total*100:.1f}%")
    print(f"    Buzz      → {buzz}/{total}     = {buzz/total*100:.1f}%")
    print(f"    FizzBuzz  → {fizzbuzz}/{total}     = {fizzbuzz/total*100:.1f}%")
    print(f"    Plain     → {plain}/{total}    = {plain/total*100:.1f}%")
    print()


def main():
    START = 1
    END   = 50

    print_banner("Logic Builder — FizzBuzz 1 to 50 🔢")
    print()
    print("  Rules:")
    print("    • Divisible by 3        → Fizz")
    print("    • Divisible by 5        → Buzz")
    print("    • Divisible by 3 and 5  → FizzBuzz")
    print("    • Otherwise             → the number itself")

    print()
    print_banner("FizzBuzz Sequence 🔁")

    fizz, buzz, fizzbuzz, plain = print_fizzbuzz_table(START, END)

    print_summary(fizz, buzz, fizzbuzz, plain, END - START + 1)

    print_banner("Fun Facts 💡")
    print()
    print(f"  First Fizz     → {next(n for n in range(START, END+1) if fizzbuzz_label(n) == 'Fizz')}")
    print(f"  First Buzz     → {next(n for n in range(START, END+1) if fizzbuzz_label(n) == 'Buzz')}")
    print(f"  First FizzBuzz → {next(n for n in range(START, END+1) if fizzbuzz_label(n) == 'FizzBuzz')}")
    print(f"  Last FizzBuzz  → {max(n for n in range(START, END+1) if fizzbuzz_label(n) == 'FizzBuzz')}")
    print()
    print("=" * 52)
    print("  Logic Builder complete! 🎉")
    print("=" * 52)
    print()


# ── Entry point ─────────────────────────────────────────────
if __name__ == "__main__":
    main()