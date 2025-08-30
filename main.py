# Напишите программу, с помощью которой можно искать информацию на Википедии с помощью консоли.
# 1. Спрашивать у пользователя первоначальный запрос.
# 2. Переходить по первоначальному запросу в Википедии.
# 3. Предлагать пользователю три варианта действий:
# листать параграфы текущей статьи;
# перейти на одну из связанных страниц — и снова выбор из двух пунктов:
# - листать параграфы статьи;
# - перейти на одну из внутренних статей.
# Выйти из программы.

import time
import random
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

browser = None

def read_paragraphs():
    paragraphs = browser.find_elements(By.TAG_NAME, "p")
    for paragraph in paragraphs:
        print(paragraph.text)
        user_input = input(f"Нажмите Enter чтобы продолжить или введите 'q' для выхода к меню: ")
        if user_input == 'q':
            return False
    return True


def find_hatnotes():
    found_hatnotes = []
    for element in browser.find_elements(By.TAG_NAME, "div"):
        cl = element.get_attribute("class")
        if cl and "navigation-not-searchable" in cl:
            found_hatnotes.append(element)
    return found_hatnotes

try:
    browser = webdriver.Chrome()
    browser.get("https://ru.wikipedia.org/wiki/Заглавная_страница")
    assert "Википедия" in browser.title

    # Поиск статьи по запросу пользователя
    search_user = input(f"Введите ваш поисковый запрос: ")
    search_box = browser.find_element(By.ID, "searchInput")
    search_box.send_keys(search_user)
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)
    try:
        a = browser.find_element(By.LINK_TEXT, search_user)
        a.click()
    except:
        print("Статья не найдена")

    while True:
        print("\n--- Главное меню ---")
        print("Выберите действие: \n1. Листать параграфы текущей статьи\n2. Переход на одну из внутренних статей\n3. Выход")
        choice = int(input("Введите номер действия: "))

# Листать параграфы текущей статьи
        if choice == 1:
            continue_reading = read_paragraphs()
            if not continue_reading:
                continue

# Переход на одну из внутренних статей
        elif choice == 2:
            hatnotes = find_hatnotes()
            if not hatnotes:
                print("Внутренних статей не найдено")
                continue

            print("Ищу внутренние ссылки на текущей странице...")
            hatnote = random.choice(hatnotes)
            try:
                link_element = hatnote.find_element(By.TAG_NAME, "a")
                href = link_element.get_attribute("href")
                print(f"Переход по ссылке: {href}")
                browser.get(href)
            except Exception as e:
                print(f"Ошибка при получении ссылки: {e}")
# Выход
        elif choice == 3:
            print("Выход")
            break
finally:
    browser.quit()

