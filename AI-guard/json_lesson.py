import json

employees = { "name": "Андрей",
    "position": "Python Developer",
    "salary": 10000} 

result = json.dumps(employees)
print(result)
restored_employee = json.loads(result)
print(restored_employee)
print(restored_employee["name"])