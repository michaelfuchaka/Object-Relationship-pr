
# Example 1: Teacher-Course Relationship (One-to-Many)
class Course:                                                        #Defines a new blueprint (class) for course objects.
    def __init__(self, name, code, credits):                         #Constructor: runs automatically when you create a Course.
        self.name = name                                             #It expects 3 pieces of data: name, code, and credits.
        self.code = code                                             #Saves those inputs onto the instance (self) so each course carries its own name, code, and credit count.
        self.credits = credits

    def __str__(self):                                               #__str__ controls how the object prints (e.g., via print(course)).                    
        return f"{self.code}: {self.name} ({self.credits} credits)"  #Returns a string representation of the course object, showing its code, name, and credits.
    
class Teacher:
    def __init__(self,name, employee_id):                              #Constructor for Teacher class, expects name and employee_id.
        self.name = name
        self.employee_id = employee_id                                 #Saves the name and employee ID onto the instance (self).
        self.courses = []                                              #Initializes an empty list to hold courses taught by the teacher.

    def add_course(self, course):                                      #Method to add a course to the teacher's list of courses.
        self.courses.append(course)                                     #Appends the course object to the teacher's courses list.
        print(f"{course.name} assigned to {self.name}.")        #Prints confirmation that the course has been assigned to the teacher.

    def get_teaching_load(self):                                       #Method to get the total number of credits for all courses taught by the teacher.
        total_credits = sum(course.credits for course in self.courses)
        return total_credits                                           #Returns the total credits as an integer.   
    def list_courses(self):                                            #Method to list all courses taught by the teacher.
        print(f"\n{self.name} teaches:")                               #Prints the teacher's name.
        for course in self.courses:                                    #Iterates through each course in the teacher's courses list.
            print(f"  -{course}")                                      #Prints each course object, which uses the __str__ method defined in the Course class.


# Example usage
teacher1 = Teacher("Dr. Smith", "T001")                               #Creates a new Teacher object with name "Dr. Smith" and employee ID "T001".
teacher2 = Teacher("Ms. Johnson", "T002")                             #Creates another Teacher object with name "Ms. Johnson" and employee ID "T002".
teacher3 = Teacher("Ms Terry", "T003")                               #Creates a third Teacher object with name "Mr. Brown" and employee ID "T003".

# Creating Course objects 
math101 = Course("Calculus I", "MATH101", 3)                          #Creates a Course object for Calculus I with code MATH101 and 4 credits.
math102 = Course("Calculus II", "MATH102", 3)                          #Creates a Course object for Calculus II with code MATH102 and 4 credits.
physics101 = Course("Physics I", "PHYS101", 4)                        #Creates a Course object for Physics I with code PHYS101 and 4 credits.
chemistry101 = Course("Chemistry I", "CHEM101", 4)                    #Creates a Course object for Chemistry I with code CHEM101 and 4 credits.
Biology101 = Course("Biology I", "BIO101", 4)                      #Creates a Course object for Biology I with code BIO101 and 4 credits.

# Assign courses to teachers (one-to-many: one teacher, many courses)
teacher1.add_course(math101)                                         #Adds the math101 course to teacher1's list of courses.
teacher1.add_course(math102)                                         #Adds the math102 course to teacher1's list of courses.

teacher3.add_course(physics101)                                      #Adds the physics101 course to teacher1's list of courses.
teacher3.add_course(Biology101)                                       #Adds the Biology101 course to teacher1's list of courses.

teacher2.add_course(chemistry101)                                    #Adds the chemistry101 course to teacher2's list of courses.

# Display relationships
teacher1.list_courses() #Lists all courses taught by teacher1.
print(f"Total teaching load: {teacher1.get_teaching_load()} credits")

teacher2.list_courses()
print(f"Total teaching load: {teacher2.get_teaching_load()} credits")

print("\n" + "="*50)