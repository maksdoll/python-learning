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
            if policy.policy_id | policy_id:
                print ("None")
            if policy.policy_id == policy_id:
                return None
        
            
        
manager = PolicyManager()

policy1 = Policy (1, "Запрет API-ключей", "Описание правила", "Secrets", "HIGH")
policy2 = Policy (2, "Защита персональных данных", "Описание правила", "Personal Data", "HIGH")

manager.add_policy(policy1)
manager.add_policy(policy2)
print(len(manager.policies))
manager.show_all_policies()
