import csv


class InvalidSalaryError(Exception):
    """Raised when an employee's salary is negative."""
    pass


def bonus(salary, rate=0.1, *extras, **options):
    """Returns salary * rate plus extras, capped if 'cap' is provided in options."""
    total = (salary * rate) + sum(extras)
    if "cap" in options and total > options["cap"]:
        return options["cap"]
    return total


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Monthly Salary: {self.salary}, Annual: {self.annual_salary()}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Monthly Salary: {self.salary}, Team Size: {self.team_size}"


if __name__ == "__main__":
    employees_data = []
    with open("data/employees.csv", mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["id"] = int(row["id"])
            row["salary"] = int(row["salary"])
            employees_data.append(row)

    above_50k = [emp["name"] for emp in employees_data if emp["salary"] > 50000]
    print("Above 50000:", above_50k)

    raised_salaries = list(map(lambda emp: round(emp["salary"] * 1.10, 2), employees_data))

    chennai_employees = list(filter(lambda emp: emp["city"] == "Chennai", employees_data))
    print("Chennai:", [emp["name"] for emp in chennai_employees])

    mgr = Manager("Karthik", 90000, 6)
    _ = mgr.get_details()
    _ = bonus(90000, 0.1, 2000, 1500, cap=10000)

    test_salaries = [0, 30000, 45000, 60000, 90000, 52000]
    processed = []
    for sal in test_salaries:
        if sal == 0:
            continue
        processed.append(sal)
        if sal > 85000:
            break

    try:
        invalid_emp = Employee("TestUser", -500)
    except InvalidSalaryError as e:
        print(f"Error: {e}")
    finally:
        print("Transaction finished")
