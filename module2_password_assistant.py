#!/usr/bin/env python3
# ============================================================
# SDS 105 — Algorithms & Programming I
# Module 2: Password Generator & Strength Checker (Starter)
# ------------------------------------------------------------
# Students: Implement all functions marked with TODO.
# Do NOT change the completed functions or constants provided.
# ============================================================

"""
Purpose
-------
Design a console tool that checks the strength of a user-entered password
and can generate a strong password that satisfies all required rules.

Strength rules (ALL must pass):
1) Length >= 8
2) Contains >=1 uppercase letter [A–Z]
3) Contains >=1 lowercase letter [a–z]
4) Contains >=1 digit [0–9]
5) Contains >=1 symbol from: ! @ # $ % ^ & * + -
"""

from typing import Dict, List
import random
import string

# --------------------------
# Constants (do not change)
# --------------------------
UPPERS = string.ascii_uppercase      # A–Z
LOWERS = string.ascii_lowercase      # a–z
DIGITS = string.digits               # 0–9
SYMBOLS = "!@#$%^&*+-"               # Allowed symbol set

# ============================================================
# Function 1 — Strength Check (TODO)
# ============================================================

def check_strength(pw: str) -> Dict[str, bool]:
    """
    Analyze the password and return a dict of rule results.

    Returns a dictionary with keys:
      - 'length_ok': bool
      - 'has_upper': bool
      - 'has_lower': bool
      - 'has_digit': bool
      - 'has_symbol': bool
      - 'all_ok': bool  (True only if all the above are True)

    Implementation notes (use loops and conditions; no regex):
      * iterate over characters in pw and flip flags when categories appear
      * length_ok is True iff len(pw) >= 8
    """
    # Initialize flags
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False
    for chr in pw:
        if chr in UPPERS:
            has_upper=True
        elif chr in LOWERS:
            has_lower=True
        elif chr in DIGITS:
            has_digit=True
        elif chr in SYMBOLS:
            has_symbol=True
    length_ok=len(pw)>=8
    weak_pattern = ("password" in pw.lower()) or ("12345" in pw) or len(pw)<12
    
    all_ok=length_ok and has_upper and has_lower and has_digit and has_symbol and not weak_pattern
    
    return {
        'length_ok': length_ok,
        'has_upper': has_upper,
        'has_lower': has_lower,
        'has_digit': has_digit,
        'has_symbol': has_symbol,
        'weak_pattern': weak_pattern,
        'all_ok': all_ok
    }

# ============================================================
# Function 2 — Suggestions (TODO)
# ============================================================

def suggestions_for(pw: str) -> List[str]:
    """
    Produce specific improvement suggestions for a WEAK password.

    Return a list of short advice strings, e.g.:
      - 'Use at least 8 characters.'
      - 'Add an UPPERCASE letter (A–Z).'
      - 'Add a lowercase letter (a–z).'
      - 'Add a digit (0–9).'
      - 'Add a symbol from !@#$%^&*+-.'

    Implementation notes:
      * call check_strength(pw) and inspect booleans
      * if all_ok is True, return [] (or perhaps one tip like 'Consider 12+ chars')
    """
    report=check_strength(pw)
    tips=[]
    
    
    if report['length_ok']==False:
        tips.append('Use at least 8 characters.')
    
    if report['has_upper']==False:
        tips.append('Add an UPPERCASE letter (A–Z).')
    
    if report['has_lower']==False:
        tips.append('Add a lowercase letter (a–z).')
    
    if report['has_digit']==False:
        tips.append('Add a digit (0–9).')
    
    if report['has_symbol']==False:
        tips.append('Add a symbol from !@#$%^&*+-.')
    if "password" in pw.lower() or "12345" in pw:
        tips.append('Consider using not widespread passwords')
    if len(pw)<12:
        tips.append('Consider using 12+ characters for better security.')
    if report['all_ok']==True:
        return []
    return tips


# ============================================================
# Function 3 — Password Generation (TODO)
# ============================================================

def generate_password(length: int = 12) -> str:
    """
    Generate a random password that satisfies ALL rules.

    Requirements:
      * enforce minimum length of 8 (if length < 8, set length = 8)
      * include at least one char from each category:
          - UPPERS, LOWERS, DIGITS, SYMBOLS
      * fill remaining characters from the full pool (UPPERS+LOWERS+DIGITS+SYMBOLS)
      * shuffle the characters so required categories are not predictable
      * return the resulting string

    Use the 'random' module only (no external libraries).
    """

    if length<8:
        length=8
    full_pool=UPPERS+LOWERS+DIGITS+SYMBOLS
    
    password_chars=[
        random.choice(UPPERS),
        random.choice(LOWERS),
        random.choice(DIGITS),
        random.choice(SYMBOLS)
    ]
    
    remaining_length=length-4
    for _ in range(remaining_length):
        password_chars.append(random.choice(full_pool))
    
    random.shuffle(password_chars)
    
    return ''.join(password_chars)


# ============================================================
# Function 4 — Report Printer (COMPLETED — do not modify)
# ============================================================

def print_strength_report(pw: str, report: Dict[str, bool]) -> None:
    """
    Print a neat strength report showing pass/fail for each rule and overall verdict.
    """
    def mark(ok: bool) -> str:
        return "✔" if ok else "✘"

    print("\nPassword Strength Report")
    print("------------------------")
    print(f"Length ≥ 8                 : {mark(report.get('length_ok', False))} (len={len(pw)})")
    print(f"Has UPPERCASE [A–Z]        : {mark(report.get('has_upper', False))}")
    print(f"Has lowercase [a–z]        : {mark(report.get('has_lower', False))}")
    print(f"Has digit [0–9]            : {mark(report.get('has_digit', False))}")
    print(f"Has symbol [!@#$%^&*+-]    : {mark(report.get('has_symbol', False))}")
    verdict = "STRONG ✓" if report.get("all_ok", False) else "WEAK ✗"
    print(f"Overall                    : {verdict}")


# ============================================================
# Optional: simple menu wrapper (students may extend)
# ============================================================

def main() -> None:
    MENU = """
Password Assistant
------------------
1) Enter a password to check
2) Generate a strong password
3) Quit
Choice: """
    while True:
        choice = input(MENU).strip()
        if choice == "1":
            pw = input("Enter password: ")
            try:
                rep = check_strength(pw)              # TODO function
            except NotImplementedError as e:
                print(e)
                return
            print_strength_report(pw, rep)            # completed
            if not rep.get("all_ok", False):
                try:
                    tips = suggestions_for(pw)        # TODO function
                except NotImplementedError as e:
                    print(e)
                    return
                if tips:
                    print("\nSuggestions:")
                    for t in tips:
                        print(f"- {t}")
        elif choice == "2":
            raw = input("Desired length (>=8, default 12): ").strip()
            length = int(raw) if raw.isdigit() else 12
            try:
                pw = generate_password(length)        # TODO function
            except NotImplementedError as e:
                print(e)
                return
            print(f"\nGenerated: {pw}")
            # Optional: show report to confirm it's strong
            rep = check_strength(pw)
            print_strength_report(pw, rep)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")

# Entry point guard (so imports don't auto-run the menu)
if __name__ == "__main__":
    main()