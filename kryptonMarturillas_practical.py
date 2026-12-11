from abc import ABC, abstractmethod #Abstract

class Person(ABC):
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self._age = age  # Encapsulation

    def get_age(self) -> int:
        return self._age # Reflection for Activity 2: Using get_age() lets us control how age is read and helps keep the data safe from accidental changes outside the class.

    @abstractmethod
    def role(self) -> str:
        pass


class Student(Person):
    def study(self) -> str:
        return f"{self.name} is studying"

    def role(self) -> str:
        return f"{self.name} is a student"


class Teacher(Person):
    def teach(self) -> str:
        return f"{self.name} is teaching"

    def role(self) -> str:
        return f"{self.name} is a teacher"


class Principal(Person):
    def manage_school(self) -> str:
        return f"{self.name} is managing the school"

    def role(self) -> str:
        return f"{self.name} is the principal"


class GuidanceCounselor(Person):
    def assist_students(self) -> str:
        return f"{self.name} is assisting students"

    def role(self) -> str:
        return f"{self.name} is a guidance counselor"


if __name__ == "__main__":
    # Exercises 3, 4, 7, 8
    lina = Student("Lina", 20)
    mona = Teacher("Mona", 30)
    mr_x = Principal("Mr. X", 55)
    counselor = GuidanceCounselor("Ms. Maya", 38)

    # Exercise 7 style output ordering
    print(f"Name: {lina.name}")
    print(f"Age: {lina.get_age()}")
    print(lina.study())
    print(lina.role())
    
    print("-"*10)
    print(f"Name: {mona.name}")
    print(f"Age: {mona.get_age()}")
    print(mona.teach())
    print(mona.role())
    
    print("-"*10)
    print(f"Name: {mr_x.name}")
    print(f"Age: {mr_x.get_age()}")
    print(mr_x.manage_school())
    print(mr_x.role())

    print("\n--- Guidance Counselor Check ---")
    print(f"Name: {counselor.name}")
    print(f"Age: {counselor.get_age()}")
    print(counselor.assist_students())
    print(counselor.role())

    # Exercise 9: Polymorphism
    print("\n--- Polymorphism ---")
    people: list[Person] = [lina, mona, mr_x, counselor]
    for member in people:
        print(member.role())