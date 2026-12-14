class Checker:
    def check_text (self, text):

        if not isinstance (text, str):
            return "Ошибка необходимо передать текстовую строку" 

        try:
            checking_text = text.lower()
        except AttributeError:
            return "Не удалось обработать входящий текст"

        secrets = ["api-key", "password", "secret", "token"]
        found_secrets = []
        
        
        total_count = 0
        for secret in secrets:
            secret_count = checking_text.count(secret)

            
        
            if secret_count > 0: 
                found_secrets.append((secret_count, secret))                        
                total_count += secret_count

            
        unique_count = len(found_secrets)
        report = ""       
        for number,  (secret_count, secret ) in enumerate (found_secrets, start=1):
            report += f"\n{number}. {secret} {secret_count} раз."
                   
        if found_secrets:
            return   f"Обнаружены потенциальные секреты!\nОбщее количество совпадений: {total_count}\nНайдено: {report}\nРазных типов секретов {unique_count}"
        else:             
            return "Нарушение не обнаружено"
        

checker = Checker()
print(checker.check_text("My API-KEY and password and password and token is 12345"))
print(checker.check_text("My password is 12345"))
print(checker.check_text(12345))
print(checker.check_text(None))
print(checker.check_text(["password", "token"]))
