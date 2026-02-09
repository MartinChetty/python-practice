import pickle

class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role

emp = Employee("Martin", "Developer")

with open("emp.pkl", "wb") as f:
    pickle.dump(emp, f)

with open("emp.pkl", "rb") as f:
    restored_emp = pickle.load(f)

print(restored_emp.name, restored_emp.role)
