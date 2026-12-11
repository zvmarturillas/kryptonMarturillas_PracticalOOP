**Final Reflection Questions**

1. How does encapsulation protect information in the Person class?
    Encapsulation hides data like _age inside the Person class so other parts of the program don't mess with it directly by accident. Instead, we use a method like get_age() to view it safely, which keeps our data neat and protected.

2. How does Student inherit features from Person?
    Student is set up as a child class of Person (Student(Person)), which means it automatically gets Person's attributes and methods, like name and get_age(), without us having to rewrite them. Then Student can add its own special stuff, like study() and its own role().

3. Why can role() produce different results for different objects?
    Because of polymorphism, different classes like Student, Teacher, and Principal can each define their own version of role(). When you loop through a list of people and call role(), Python runs the version that belongs to each specific object's class, giving different outputs from the same method name.

4. Why is Person made an abstract class?
    Making Person an abstract class (using ABC) stops us from creating a generic Person object directly, since real people in our school system have specific roles. It also sets a rule with an abstract role() method so every specialized class, like Student, Teacher, Principal, and GuidanceCounselor, is required to write its own role().

5. How do the four pillars work together in this program?
    - Abstraction sets the blueprint (Person with an abstract role()) so every school role follows the same structure
    - Inheritance lets Student, Teacher, Principal, and GuidanceCounselor reuse shared Person features instead of starting from scratch
    - Encapsulation keeps private details like _age safe inside Person and accessed through get_age()
    - Polymorphism lets us call role() on all of them and get each person's exact role in the school
