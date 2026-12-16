import json
from models import Policy
def save_policies(policies):
    policy_data = []   

    for policy in policies:
        policy_data.append(policy.__dict__)       

    with open("policies.json", "w", encoding="utf-8") as file:
        json.dump(policy_data, file, ensure_ascii=False, indent=4)

def load_policies():
    with open("policies.json", "r", encoding="utf-8") as file:
        loaded_policies = json.load(file)


    return loaded_policies



def restore_policies(loaded_policies):
    restored_policies = []

    for loaded_policy in loaded_policies:
        restored_policy = Policy(**loaded_policy)
        restored_policies.append(restored_policy)


    return restored_policies