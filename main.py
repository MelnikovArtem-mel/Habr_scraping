import json
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
keywords = ['python', 'web', 'database', 'duolingo']

driver = Chrome()
driver.get('https://habr.com/ru/articles/')
elements = driver.find_elements(By.CSS_SELECTOR, 'div.article-snippet')
for element in elements:
    title = element.find_element(By.CSS_SELECTOR, 'a.tm-title__link')
    head = title.text
    time = element.find_element(By.CSS_SELECTOR, 'time')
    date = time.get_attribute('title')
    link = title.get_attribute('href')
    preview = element.find_element(By.CSS_SELECTOR, 'div.article-formatted-body')
    preview_text = preview.text
    text_to_check = (head + preview_text)
    if any(word.lower() in text_to_check.lower() for word in keywords):
        print(f'{date} - {head} - {link}')

driver.quit()
