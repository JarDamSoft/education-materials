class Employee:
    def __init__(self, name):
        self.name = name

    def displayEmployeeDetails(self):
        print(self.name)


employee1 = Employee("Stephan")
employee2 = Employee("Anna")

employee1.displayEmployeeDetails()
employee2.displayEmployeeDetails()
