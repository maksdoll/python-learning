import json
from models import Policy

employees = { "name": "Андрей",
    "position": "Python Developer",
    "salary": 10000} 

result = json.dumps(employees, ensure_ascii=False, indent = 4)
print(result)
restored_employee = json.loads(result)
print(restored_employee)
print(restored_employee["name"])

policy1 = Policy( 1, "Запрет API-ключей", 
                "Запрещено передавать секретные ключи ИИ", 
                "Secrets", 
                "HIGH")

policy2 = Policy( 2, 
                "Защита персональных данных", 
                "Запрещено передавать персональные данные клиентов", 
                "Personal Data", 
                "HIGH")

policy_data = [policy1.__dict__, 
            policy2.__dict__ ]

with open ("policies.json", "w", encoding = "utf-8") as file:
    json.dump(policy_data, file, ensure_ascii=False, indent=4)

with open("policies.json", "r", encoding="utf-8") as file:
    loaded_policies = json.load(file)

print(loaded_policies [1] ["title"])

restored_policies = []

for loaded_policy in loaded_policies:
    restored_policy = Policy(**loaded_policy)
    restored_policies.append(restored_policy)    

for restored_policy in restored_policies:
    restored_policy.show_info()