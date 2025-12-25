#!/usr/bin/env python
# coding: utf-8
 
# In[ ]:
 
 
#!/usr/bin/env python3
# ============================================================
# SDS 105 вЂ” Algorithms & Programming I
# Module 1: Academic Tracker вЂ” GPA & Scholarship Status
# ------------------------------------------------------------
# Author: Aizere Dauletbayeva
# Date: 
# Instructor: Mukhtar Amirkumar
# ============================================================
 
"""
Purpose:
--------
This program allows a student to record their subjects, grades, and credit hours,
calculate the weighted GPA on a 4.0 scale, and determine their scholarship status.
It reinforces Python fundamentals: variables, lists, loops, conditions, and functions.
 
Functions to Implement:
-----------------------
1. convert_grade(percent)         в†’ Convert numeric grade to letter + points
2. calculate_gpa(subjects)        в†’ Compute weighted GPA
3. classify_scholarship(gpa)     в†’ Determine scholarship classification
4. add_subject(subjects, name, credits, percent) в†’ Add or update a subject
5. delete_subject(subjects, name) в†’ Remove a subject
6. print_report(subjects)         в†’ Display formatted GPA report (already provided)
"""
 
# ============================================================
# Function 1 вЂ” Convert Numeric Grade to Letter and Grade Points
# ============================================================
def convert_grade(percent: int) -> tuple[str, float]:
    """
    Convert a numeric grade (0вЂ“100) into letter and grade points.
 
    Parameters:
        percent (int): numeric grade between 0 and 100
 
    Returns:
        tuple: (letter: str, points: float)
    """
    # TODO: Implement conversion using the official grading scale
    if percent>=95 and percent<=100:
        return ("A", 4.00)
    elif percent>=90 and percent < 95:
        return ("A-", 3.67)
    elif percent>=85 and percent < 90:
        return ("B+", 3.33)
    elif percent>=80 and percent < 85:
        return ("B", 3.00)
    elif percent>=75 and percent < 80:
        return ("B-", 2.67)
    elif percent>=70 and percent < 75:
        return ("C+", 2.33)
    elif percent>=65 and percent < 70:
        return ("C", 2.00)
    elif percent>=60 and percent < 65:
        return ("C-", 1.67)
    elif percent>=55 and percent < 60:
        return ("D+", 1.33)
    elif percent>=50 and percent < 55:
        return ("D", 1.00)
    elif percent>=25 and percent < 50:
        return ("FX", 0.00)
    elif percent>=0 and percent < 25:
        return ("F", 0.00)
    else:
        return ("Error: Please enter an integer in [0, 100]")
pass
 
 
# ============================================================
# Function 2 вЂ” Calculate Weighted GPA
# ============================================================
 
def calculate_gpa(subjects: list[tuple[str, int, int]]) -> float:
    total_points=0
    total_credits=0
    """
    Calculate the weighted GPA using subject credits and grade points.
 
    Parameters:
        subjects (list of tuples): [(subject_name, credits, percent), ...]
 
    Returns:
        float: Weighted GPA rounded to 2 decimals
    """
    # TODO: Loop through subjects
    for subj in subjects:
        subject_name,credits,percent=subj
        letter,grade_points=convert_grade(percent)
        point_for_one_subj=credits*grade_points
        total_points=total_points+point_for_one_subj
        total_credits=total_credits+credits
    if total_credits==0:
        print("No subjects entered")
        return gpa==0.0 
    gpa=total_points/total_credits
    # - Convert numeric grade to grade points (use convert_grade)
    # - Multiply points * credits and accumulate
    # - Compute GPA = total_points / total_credits
    # - Return GPA rounded to 2 decimals
    return (round(gpa,2))
pass
 
 
# ============================================================
# Function 3 вЂ” Scholarship Classification
# ============================================================
 
def classify_scholarship(gpa: float) -> str:
    """
    Classify scholarship status based on GPA.
 
    Parameters:
        gpa (float): Weighted GPA
 
    Returns:
        str: Scholarship category
    """
    # TODO: Implement classification
    # GPA в‰Ґ 3.8           в†’ DeanвЂ™s List + Merit Scholarship
    # 3.5 в‰¤ GPA < 3.8     в†’ Merit Scholarship
    # 2.0 в‰¤ GPA < 3.5     в†’ No Scholarship
    # GPA < 2.0           в†’ Scholarship Lost
    if gpa>=3.8:
        return "Dean’s List + Merit Scholarship"
    elif gpa>=3.5 and gpa<3.8:
        return "Merit Scholarship"
    elif gpa>=2.0 and gpa<3.5:
        return "No Scholarship"
    elif gpa<2.0:
        return "Scholarship Lost"
    pass
 
 
# ============================================================
# Function 4 вЂ” Add or Update Subject
# ============================================================
 
def add_subject(subjects: list, name: str, credits: int, percent: int) -> None:
    """
    Add a new subject or update an existing one.
 
    Parameters:
        subjects (list): List of subjects
        name (str): Subject name
        credits (int): Credit hours
        percent (int): Numeric grade
    """
    # TODO:
    # - Validate credits (> 0) and percent (0вЂ“100)
    # - Check if subject already exists в†’ update it
    # - Otherwise, append new record
    if credits <= 0:
        print("Error: Credits must be positive")
        return
    if percent < 0 or percent > 100:
        print("Error: Please enter an integer in [0, 100]")
        return
 
    for i in range(len(subjects)):
        current_name,current_credits,current_percent=subjects[i]
        if current_name==name:
            subjects[i]=(name,credits,percent)
            letter,points=convert_grade(percent)
            print(f"✓ Updated: {name} → {credits} credits, {percent}% ({letter}/{points})")
            return
    subjects.append((name,credits,percent))
    letter, points = convert_grade(percent)
    print(f"✓ Added: {name} → {credits} credits, {percent}% ({letter}/{points})")
    pass
 
 
# ============================================================
# Function 5 вЂ” Delete Subject
# ============================================================
 
def delete_subject(subjects: list, subject_name: str) -> bool:
    """
    Delete a subject by name.
 
    Parameters:
        subjects (list): List of subjects
        name (str): Subject name
 
    Returns:
        bool: True if deleted, False if not found
    """
    # TODO:
    # - Search for subject name (case-insensitive)
    # - If found в†’ remove and return True
    # - If not found в†’ return False
    for subject in subjects:
        if subject_name in subject:
            subjects.remove(subject)
            return True
        else:
            return False
    pass
 
 
# ============================================================
# Function 6 вЂ” Print GPA Report  (Provided and Complete)
# ============================================================
 
def print_report(subjects: list[tuple[str, int, int]]) -> None:
    """
    Print a formatted table of subjects, grades, GPA, and scholarship status.
    """
    if not subjects:
        print("\nNo subjects entered.\n")
        return
 
    total_credits = 0
    total_points = 0
 
    print("\n+------------------------------+---------+---------+--------+--------+")
    print("| Subject                      | Credits | Percent | Letter | Points |")
    print("+------------------------------+---------+---------+--------+--------+")
    for name, credits, percent in subjects:
        letter, gp = convert_grade(percent)
        total_credits += credits
        total_points += gp * credits
        print(f"| {name:<28} | {credits:^7} | {percent:^7} | {letter:^6} | {gp:^6.2f} |")
 
    print("+------------------------------+---------+---------+--------+--------+")
    gpa = round(total_points / total_credits, 2)
    status = classify_scholarship(gpa)
    print(f"| Total Credits                | {total_credits:^7} |         |        |        |")
    print(f"| Weighted GPA                 |         |         |        | {gpa:^6.2f} |")
    print(f"| Scholarship Status            |         |         |        | {status:<24} |")
    print("+------------------------------+---------+---------+--------+--------+\n")
 
 
# ============================================================
# Example Usage (for Testing)
# ============================================================
 
if __name__ == "__main__":
    subjects = []
 
    # Example simulated interaction
    add_subject(subjects, "Calculus I", 4, 96)
    add_subject(subjects, "Physics I", 3, 90)
    add_subject(subjects, "Programming", 4, 91)
    add_subject(subjects, "Academic Writing", 2, 80)
 
    print_report(subjects)
def menu():
    SUBMENU = """
Academic Tracker — GPA & Scholarship
-----------------------
1) Add subject
2) Update subject
3) Delete subject
4) View report
5) GPA trend (add current GPA)
6) View GPA trend
7) Back to main menu
Choice: """
    
    subjects = []
    semesters = []
    
    while True:
        choice=input(SUBMENU).strip()        
        if choice=="1":
            name=input("Subject name: ").strip()
            if not name:
                print("→ Error: Subject name cannot be empty.")
                continue
            while True:
                try:
                    credits=int(input("Credits (positive int): ").strip())
                    if credits>0:
                        break
                    else:
                        print("→ Error: Please enter a positive integer.")
                except ValueError:
                    print("→ Error: Please enter a positive integer.")        
            while True:
                try:
                    percent=int(input("Percent (0–100): ").strip())
                    if 0<=percent<=100:
                        break
                    else:
                        print("→ Error: Please enter an integer in [0, 100]")
                except ValueError:
                    print("→ Error: Please enter an integer in [0, 100]")
            subject_exists=False
            for i in range(len(subjects)):
                if subjects[i][0]==name:
                    subjects[i]=(name,credits,percent)
                    letter,points=convert_grade(percent)
                    print(f"→ Updated existing: {name} → ({credits} cr, {percent}%) → {letter} / {points:.2f}")
                    subject_exists=True
                    break
            if not subject_exists:
                subjects.append((name,credits,percent))
                letter,points=convert_grade(percent)
                print(f"→ Added: {name} ({credits} cr, {percent}%) → {letter} / {points:.2f}")
        elif choice=="2":
            subject_name=input("Enter subject to update: ").strip()
            if not subjects:
                print("→ Subject not found.")
                continue
            subject_name=input("Enter subject to update: ").strip()
            if not subject_name:
                print("→ Error: Subject name cannot be empty.")
                continue
            subject_found=False
            for i in range(len(subjects)):
                if subjects[i][0]==subject_name:
                    current_name,current_credits,current_percent = subjects[i]
                    current_letter,current_points=convert_grade(current_percent)
                    print(f"Current → credits={current_credits}, percent={current_percent} ({current_letter} / {current_points:.2f})")
                    while True:
                        try:
                            new_credits=int(input("New credits: "))
                            if new_credits>0:
                                break
                            else:
                                print("→ Error: Please enter a positive integer.")
                        except ValueError:
                            print("→ Error: Please enter a positive integer.")
                    while True:
                        try:
                            new_percent=int(input("New percent (0–100): "))
                            if 0<=new_percent<=100:
                                break
                            else:
                                print("→ Error: Please enter an integer in [0, 100]")
                        except ValueError:
                            print("→ Error: Please enter an integer in [0, 100]")
                    subjects[i]=(current_name,new_credits,new_percent)
                    new_letter,new_points=convert_grade(new_percent)
                    print(f"→ Updated → credits={new_credits}, percent={new_percent} ({new_letter} / {new_points:.2f})")
                    subject_found=True
                    break
            
            if not subject_found:
                print("→ Subject not found.")
        elif choice=="3":
            subject_name = input("Enter subject to delete: ").strip()
            if not subjects:
                print("→ Subject not found.")
                continue
            if not subject_name:
                print("→ Error: Subject name cannot be empty.")
                continue
            subject_found = False
            for i in range(len(subjects)):
                if subjects[i][0]==subject_name:
                    deleted_name=subjects[i][0]
                    subjects.pop(i)
                    print(f"→ Deleted: {deleted_name}")
                    subject_found = True
                    break
            if not subject_found:
                print("→ Subject not found.")
        elif choice=="4":
            if not subjects:
                print("→ No data. GPA: N/A")
            else:
                print_report(subjects)
        elif choice=="5":
            if not subjects:
                print("→ No subjects available to calculate GPA.")
                continue     
            semester_name = input("Semester label (e.g., 'Fall 2025'): ").strip()
            if not semester_name:
                print("→ Semester label cannot be empty.")
                continue
            gpa=calculate_gpa(subjects)
            semester_found=False
            for i in range(len(semesters)):
                if semesters[i][0]==semester_name:
                    semesters[i]=(semester_name,gpa)
                    print(f"→ Updated semester: {semester_name} → {gpa:.2f}")
                    semester_found=True
                    break
            if not semester_found:
                semesters.append((semester_name, gpa))
                print(f"→ Added semester: {semester_name} → {gpa:.2f}")
        elif choice=="6":
            if not semesters:
                print("→ No semester GPAs recorded.")
            else:
                print(f"Semester GPA Trend\n------------------")
                for semester_name,gpa_value in semesters:
                    trend= classify_scholarship(gpa_value)
                    print(f"{semester_name} : {gpa_value:.2f} {trend}")
        elif choice=="7":
            print("Returning to main menu...")
            break
        else:
            print("Please enter 1–7.")
def main():
    menu()
 
if __name__ == "__main__":
    main()