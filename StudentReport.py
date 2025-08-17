# Student Report Generator
# Developed by Pavithran

def grade(marks):
    if marks >= 90: return "A+"
    elif marks >= 75: return "A"
    elif marks >= 60: return "B"
    elif marks >= 50: return "C"
    else: return "Fail"

def main():
    name = input("Enter student name: ")
    maths = int(input("Maths: "))
    physics = int(input("Physics: "))
    english = int(input("English: "))

    total = maths + physics + english
    avg = total / 3
    print("\n===== Report Card =====")
    print(f"Name   : {name}")
    print(f"Total  : {total}")
    print(f"Average: {avg:.2f}")
    print(f"Grade  : {grade(avg)}")

if __name__ == "__main__":
    main()
