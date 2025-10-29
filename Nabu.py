from abc import ABC, abstractmethod

# Abstract Base Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display_info(self):
        pass

# Derived Class - Student
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def display_info(self):
        print("\n[Student]")
        print(f"Name: {self.name}, Age: {self.age}, ID: {self.student_id}")

# Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display_info(self):
        print("\n[Teacher]")
        print(f"Name: {self.name}, Age: {self.age}, Subject: {self.subject}")

# Main Program 
def main():
    people = []

    while True:
        print("\n--- OOP Concepts Menu ---")
        print("1. Add Student")
        print("2. Add Teacher")
        print("3. Show All People")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            name = input("Enter student's name: ")
            age = int(input("Enter student's age: "))
            student_id = input("Enter student ID: ")
            people.append(Student(name, age, student_id))

        elif choice == '2':
            name = input("Enter teacher's name: ")
            age = int(input("Enter teacher's age: "))
            subject = input("Enter subject taught: ")
            people.append(Teacher(name, age, subject))

        elif choice == '3':
            print("\n--- People in System ---")
            for person in people:
                person.display_info()

        elif choice == '4':
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice. Please try again.")


main()

