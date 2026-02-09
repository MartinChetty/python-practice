import json

class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role

emp = Employee("Martin", "Developer")

json_data = json.dumps(emp.__dict__)
print(json_data)
