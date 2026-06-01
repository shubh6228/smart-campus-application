import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def register_student():
    student_name = input('Enter student name: ').strip()
    score = float(input('Enter exam score (0-100): '))

    if score >= 90 and score <= 100:
        grade = 'A'
        remark = 'Excellent'
    elif score >= 75:
        grade = 'B'
        remark = 'Very Good'
    elif score >= 60:
        grade = 'C'
        remark = 'Good'
    elif score >= 40:
        grade = 'D'
        remark = 'Average'
    else:
        grade = 'F'
        remark = 'Needs Improvement'

    print('--- Student Report ---')
    print('Name:', student_name)
    print('Score:', score)
    print('Grade:', grade)
    print('Performance Remark:', remark)
    return {'name': student_name, 'score': score, 'grade': grade, 'remark': remark}

def manage_enrollment():
    courses = []
    max_courses = 5
    while True:
        if len(courses) >= max_courses:
            print('Maximum course limit reached!')
            break
        course_name = input("Enter course name (or 'done' to finish): ").strip()
        if course_name.lower() == 'done':
            break
    credits = input('Enter credit value: ').strip()
    if not credits.isdigit():
        print('Invalid credit value! Skipping...')
    credits = int(credits)
    if credits <= 0:
        print('Credit must be positive! Skipping...')
    courses.append((course_name, credits))
    print(f"Course '{course_name}' with {credits} credits added.")
    print('--- Enrollment Report ---')
    for course, credit in courses:
        print(f'Course: {course}, Credits: {credit}')
    print('Total courses enrolled:', len(courses))
    return courses

def manage_student_records():
    students = []
    students.append({'name': 'Priya', 'age': 20, 'grades': [85, 90, 78]})
    students.append({'name': 'Rahul', 'age': 21, 'grades': [72, 88, 91]})
    students.append({'name': 'Anita', 'age': 19, 'grades': [95, 89, 92]})
    
    print('=== Student Records ===')
    for student in students:
        avg = sum(student['grades']) / len(student['grades'])
    print('Name:', student['name'])
    print('Grades:', student['grades'])
    print('Average:', round(avg, 2))

    event_A = {'Priya', 'Rahul', 'Anita', 'Kiran'}
    event_B = {'Rahul', 'Anita', 'Sneha'}
    print('Common Participants:', event_A & event_B)
    print('All Participants:', event_A | event_B)
    print('Only Event A:', event_A - event_B)
    return students

def sort_and_search():
    student_ids = [105, 102, 110, 108, 101, 115]
    print('Original IDs:', student_ids)

    # Bubble Sort
    ids_bubble = student_ids.copy()
    n = len(ids_bubble)
    for i in range(n):
        for j in range(0, n-i-1):
            if ids_bubble[j] > ids_bubble[j+1]:
                ids_bubble[j], ids_bubble[j+1] = ids_bubble[j+1], ids_bubble[j]
                print('Sorted IDs (Bubble Sort):', ids_bubble)

    # Selection Sort
    ids_sel = student_ids.copy()
    for i in range(len(ids_sel)):
        min_idx = i
        for j in range(i+1, len(ids_sel)):
            if ids_sel[j] < ids_sel[min_idx]:
                min_idx = j
        ids_sel[i], ids_sel[min_idx] = ids_sel[min_idx], ids_sel[i]
        print('Sorted IDs (Selection Sort):', ids_sel)

    target = int(input('Enter Student ID to search: ')) # Linear Search
    for i in range(len(ids_bubble)):
        if ids_bubble[i] == target:
            print(f'Linear Search: ID {target} found at index {i}')
            break
        # Binary Search
    low, high, found = 0, len(ids_bubble)-1, -1
    while low <= high:
        mid = (low+high)//2
        if ids_bubble[mid] == target:
            found = mid
            break
        elif ids_bubble[mid] < target:
            low = mid+1
        else:
            high = mid-1
    print(f'Binary Search: ID {target} found at index {found}')

def fee_calculator_menu():
    def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
        total_fee = tuition_fee + hostel_fee + transportation_fee
        return total_fee

    total1 = calculate_fee(50000)
    print('Total Fee (Tuition only):', total1)
    total2 = calculate_fee(50000, hostel_fee=30000)
    print('Total Fee (Tuition + Hostel):', total2)
    total3 = calculate_fee(50000, hostel_fee=30000, transportation_fee=10000)
    print('Total Fee (Tuition + Hostel + Transport):', total3)

def file_management_module():
    with open('student_records.txt', 'w') as file:
        file.write('ID,Name,Marks\n')
        file.write('101,Arjun,85\n')
        file.write('102,Meera,92\n')
        file.write('103,Ravi,76\n')
        file.write('104,Anita,89\n')
    print('Records written successfully.')

    with open('student_records.txt', 'r') as file:
        records = file.readlines()
    for record in records:
        print(record.strip())
    total_students, total_marks, highest_marks = 0, 0, -1
    top_student = ''
    for record in records[1:]:
        parts = record.strip().split(',')
        marks = int(parts[2])
        total_students += 1
        total_marks += marks
    if marks > highest_marks:
        highest_marks = marks
        top_student = parts[1]
    print('Average Marks:', total_marks/total_students)
    print('Top Student:', top_student, 'with', highest_marks, 'marks')

def main():
    while True:
        print("=== SMART CAMPUS INFORMATION SYSTEM ===")
        print("1. Student Registration & Grade Evaluation")
        print("2. Course Enrollment Management")
        print("3. Student Record Data Management")
        print("4. Sorting & Searching Student IDs")
        print("5. Fee Calculation")
        print("6. File Handling - Academic Records")
        print("7. Directory Scanner")
        print("8. Performance Analytics")
        print("0. Exit")

def directory_scanner_module():
    class MissingFileOrFolderError(Exception):
        pass

    def scan_directory(path):
        try:
            if not os.path.exists(path):
                raise FileNotFoundError(f'Invalid path: {path}')
            for root, dirs, files in os.walk(path):
                level = root.replace(path, '').count(os.sep)
                indent = '	' * level
                print(f'{indent}{os.path.basename(root)}/')
                for f in files:
                    print(f'	{indent}{f}')
                if not files and not dirs:
                    raise MissingFileOrFolderError(f'Empty folder: {root}')
        except FileNotFoundError as e:
            print(f'Error: {e}')
        except MissingFileOrFolderError as e:
            print(f'Custom Error: {e}')
        except Exception as e:
            print(f'Unexpected Error: {e}')

def analyze_performance():
    df = pd.read_csv('student_performance.csv')
    print(df.describe())
    scores = df[['Math', 'Science', 'English']].to_numpy()
    print('Mean:', np.mean(scores, axis=0))
    print('Median:', np.median(scores, axis=0))
    print('Std Dev:', np.std(scores, axis=0))
    print('Top Math:', df.loc[df['Math'].idxmax(), 'Name'])
    print('Top Science:', df.loc[df['Science'].idxmax(), 'Name'])
    print('Top English:', df.loc[df['English'].idxmax(), 'Name'])
    subjects = ['Math', 'Science', 'English']
    plt.bar(subjects, np.mean(scores, axis=0), color=['blue','green','orange'])
    plt.title('Average Scores per Subject')
    plt.show()
    df.plot(x='Name', y=['Math','Science','English'], kind='bar')
    plt.title('Student Performance Comparison')
    plt.show()

choice = input("Enter your choice (0-8): ").strip()
if choice == "1":
    register_student()
elif choice == "2":
    manage_enrollment()
elif choice == "3":
    manage_student_records()
elif choice == "4":
    sort_and_search()
elif choice == "5":
    fee_calculator_menu()
elif choice == "6":
    file_management_module()
elif choice == "7":
    directory_scanner_module()
elif choice == "8":
    analyze_performance()
elif choice == "0":
    print("Goodbye!")
else:
    print("Invalid choice.")

if name == " main ":
    main()
