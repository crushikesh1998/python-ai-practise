#why classws are needed ?  =>bundle data  and behaviour into single entity

class Employee:
    def __init__(self,name,salary):
        # property 
        self.name = name
        self.salary = salary

    def calculate_bonus(self): #method
        return  self.salary * 0.10

    
    
emp1 = Employee("Mahi",80000)
emp2 = Employee("Mahi",80000) 

#emp1 and 2 are the instance of class  which we created

print(emp1.name)

print(emp1.calculate_bonus())

from datetime import date
class Human :
    def __init__(self,name, date_of_birth):
        self.name = name
        self.date_of_birth = date_of_birth
    
    def get_age(self):
        current_year = date.today().year
        return current_year - self.date_of_birth

    def introduction (self):
        print(f"Hello , my name is {self.name} and im {self.date_of_birth}  year old")

rushit = Human("Rushikesh",1999)
print(rushit.get_age())



#pydantic
from pydantic import BaseModel

class Recipe(BaseModel):
    title : str
    calories : int


daal = Recipe(title ="Yelllow",calories= 90)
print(daal.title)