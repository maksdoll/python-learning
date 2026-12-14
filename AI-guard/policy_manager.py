# Pet - project policy_manager.py

from models import Policy

class PolicyManager:
    def __init__(self):
        self.policies = []

    def add_policy(self, policy):
        self.policies.append(policy)

    def show_all_policies(self):
        for policy in self.policies:
            policy.show_info()
    
    def find_policy_by_id(self, policy_id):
        for policy in self.policies:
            if policy.policy_id == policy_id:
                return policy
        return None

    def delete_policy (self, policy_id):
        self.find_policy_by_id(policy_id)
        found_policy = self.find_policy_by_id(policy_id)
        if found_policy is None:
                return False
        self.policies.remove(found_policy)
        return True
    
    def set_policy_status (self, policy_id, status):
        found_policy = self.find_policy_by_id(policy_id)
        if found_policy is None:
            return False
        found_policy.is_active = status
        return True
    
    def show_active_policies (self):
        for policy in self.policies:
            if policy.is_active:   
                policy.show_info()

       

manager = PolicyManager()

policy1 = Policy (1, "Запрет API-ключей", "Описание правила", "Secrets", "HIGH" )
policy2 = Policy (2, "Защита персональных данных",  "Описание правила", "Personal Data", "HIGH")






manager.add_policy(policy1)
manager.add_policy(policy2)
print(len(manager.policies))
manager.show_all_policies()

manager.set_policy_status(1, False)
policy = manager.find_policy_by_id(1)
print(policy.is_active)


manager.set_policy_status(1, True)
policy = manager.find_policy_by_id(1)
print(policy.is_active)


manager.set_policy_status(1, False)
print("Активные правила: ")
manager.show_active_policies()


found_policy = manager.find_policy_by_id(2)
if found_policy:
    found_policy.show_info()
else:
    print("Правило не найдено")
print(manager.find_policy_by_id(99))


print("До удаления:", len(manager.policies))

result = manager.delete_policy(1)
print("Удаление:", result)

print("После удаления: ", len(manager.policies))

result = manager.delete_policy(99)
print("Удаление: ", result)


