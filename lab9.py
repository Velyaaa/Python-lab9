import re
import os
from collections import Counter

def find_emails(text):
    """Пошук усіх електронних адрес у тексті."""
    # Регулярний вираз для пошуку email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    return re.findall(email_pattern, text)

def analyze_domains(emails):
    """Додатковий функціонал: аналіз частоти використання доменів."""
    domains = [email.split('@')[1] for email in emails]
    return Counter(domains)

def anonymize_text(text):
    """Додатковий функціонал: приховування email-адрес у тексті."""
    email_pattern = r'\b([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})\b'
    # Залишаємо першу літеру, решту до @ замінюємо на зірочки
    anonymized = re.sub(email_pattern, r'\1***\2', text)
    return anonymized

def main():
    print("=" * 60)
    print(" ПРОГРАМА ДЛЯ АНАЛІЗУ ЕЛЕКТРОННИХ АДРЕС (REGEX) ")
    print("=" * 60)

    # Демонстраційний текст (може бути зчитаний з файлу)
    sample_text = """
    Контакти наших співробітників:
    - Іван: ivan.petrenko@gmail.com
    - Марія: maria_99@ukr.net
    - Техпідтримка: support@kpi.ua, helpdesk@kpi.ua
    - Некоректний email: bad-email@.com
    Надсилайте ваші резюме на hr.department@company.com!
    """

    print("\n--- Вихідний текст ---")
    print(sample_text.strip())

    # 1. Пошук електронних адрес
    emails = find_emails(sample_text)
    print("\n--- Знайдені електронні адреси ---")
    if emails:
        for idx, email in enumerate(emails, 1):
            print(f"{idx}. {email}")
    else:
        print("Електронних адрес не знайдено.")

    # 2. Аналіз доменів (додатковий функціонал)
    if emails:
        print("\n--- Статистика по доменах ---")
        domain_stats = analyze_domains(emails)
        for domain, count in domain_stats.items():
            print(f"- {domain}: {count} шт.")

    # 3. Анонімізація тексту (додатковий функціонал)
    print("\n--- Анонімізований текст (для збереження конфіденційності) ---")
    safe_text = anonymize_text(sample_text)
    print(safe_text.strip())

    # 4. Збереження результату у файл
    output_filename = "anonymized_emails.txt"
    try:
        with open(output_filename, "w", encoding="utf-8") as file:
            file.write(safe_text)
        print(f"\n[*] Анонімізований текст успішно збережено у файл '{output_filename}'.")
    except Exception as e:
        print(f"[!] Помилка збереження файлу: {e}")

if __name__ == "__main__":
    main()