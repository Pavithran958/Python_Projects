# Student Marks Management System
# Developed by Pavithran

def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"

def main():
    print("===== Student Marks Management System =====")
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    
    subjects = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]
    marks = []
    
    for subject in subjects:
        score = float(input(f"Enter marks for {subject} (out of 100): "))
        marks.append(score)
    
    total = sum(marks)
    avg = total / len(subjects)
    grade = calculate_grade(avg)
    
    print("\n----- Student Report -----")
    print(f"Name       : {name}")
    print(f"Roll No    : {roll}")
    print(f"Total Marks: {total} / {len(subjects) * 100}")
    print(f"Average    : {avg:.2f}")
    print(f"Grade      : {grade}")
    print("---------------------------")

if __name__ == "__main__":
    main()
