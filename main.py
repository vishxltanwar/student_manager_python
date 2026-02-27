from models.student import Student

# HashMap: student_id -> Student object (O(1) lookup)
students = {}

def add_student():
    name = input("Name: ")
    age = int(input("Age: "))
    sid = input("Student ID: ")
    grade = input("Grade (A/B/C/D/F): ").upper()
    if sid in students:
        print("❌ ID already exists.")
        return
    students[sid] = Student(name, age, sid, grade)
    print("✅ Student added!")

def view_all():
    if not students:
        print("No students found.")
        return
    for s in students.values():
        print(s.info())

def search_student():
    sid = input("Enter Student ID: ")
    if sid in students:       # O(1) HashMap lookup
        print(students[sid].info())
    else:
        print("❌ Student not found.")

def update_grade():
    sid = input("Enter Student ID: ")
    if sid in students:
        new_grade = input("New grade: ").upper()
        students[sid].update_grade(new_grade)
        print("✅ Grade updated!")
    else:
        print("❌ Not found.")

def delete_student():
    sid = input("Enter Student ID: ")
    if sid in students:
        del students[sid]
        print("✅ Deleted.")
    else:
        print("❌ Not found.")

def menu():
    print("\n📚 Student Record Manager")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search by ID")
    print("4. Update Grade")
    print("5. Delete Student")
    print("6. Exit")

def main():
    while True:
        menu()
        choice = input("Choose: ")
        if choice == "1": add_student()
        elif choice == "2": view_all()
        elif choice == "3": search_student()
        elif choice == "4": update_grade()
        elif choice == "5": delete_student()
        elif choice == "6":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()