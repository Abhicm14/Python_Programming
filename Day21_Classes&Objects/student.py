class Student:
    school_name = "Python High School" #Class Variable
    total_students = 0

    def __init__(self,name,age,grade):
        self.name = name #instance variable
        self.age = age
        self.grade = grade
        Student.total_students += 1 #Increment class variable
        
    def info(self):
        print(f"Name : {self.name}, Age : {self.age}, Grade : {self.grade}")

    def is_passing(self):
        return self.grade >= 60

    def study(self, hours):
        self.grade += hours * 2
        if self.grade > 100:
            self.grade = 100
        print(f"{self.name} studied for {hours} hours. New Grade: {self.grade}%")
        
    def __str__(self):
        return f"Student({self.name}, Grade: {self.grade}%)"

    @classmethod
    def show_total(cls):
        print(f"Total students: {cls.total_students}")


student1 = Student("Alice", 22,85)
student2 = Student("Bob", 21,90)
student3 = Student("Charlie",23, 78)

student1.info()
student2.info()

print(student1.is_passing())
print(student2.is_passing())

print(student1)  
print(student2)

#student2.study(10) 
#student2.study(20)
Student.show_total()