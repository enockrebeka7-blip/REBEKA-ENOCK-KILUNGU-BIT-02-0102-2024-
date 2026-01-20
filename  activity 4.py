
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_pay(self):
        return self.salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_pay(self):
        return self.salary + self.bonus

employee = Employee("dorcass", 400000)
manager = Manager("Rebecca", 600000, 100000)

print("Employee Pay:", employee.calculate_pay())
print("Manager Pay:", manager.calculate_pay())