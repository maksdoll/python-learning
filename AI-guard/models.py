# Pet - project Policy.py

class Policy:
    def __init__(self, policy_id, title, description, category, severity, is_active = True):
        self.policy_id = policy_id
        self.title = title
        self.description = description
        self.category = category
        self.severity = severity
        self.is_active = is_active

    def show_info(self):
        print("ID правила: ", self.policy_id)
        print("Название: ", self.title)
        print("Описание: ", self.description)
        print("Категория: ", self.category)
        print("Активность: ", self.is_active)
        print("Уровень риска: ", self.severity)

policy1 = Policy( 1, "Запрет API-ключей", 
                "Запрещено передавать секретные ключи ИИ", 
                "Secrets", 
                "HIGH")

policy2 = Policy( 2, 
                "Защита персональных данных", 
                "Запрещено передавать персональные данные клиентов", 
                "Personal Data", 
                "HIGH")

policy1.show_info()
policy2.show_info()