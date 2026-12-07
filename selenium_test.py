from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from math import sin
from math import log as ln

try:
    link = "http://suninjuly.github.io/redirect_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)


    # Ваш код, который заполняет обязательные поля
    button = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    button.click()

    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)

    x = int(browser.find_element(By.CSS_SELECTOR, '#input_value').text)

    equation = ln(abs(12*sin(x)))

    form = browser.find_element(By.CSS_SELECTOR, 'input')
    form.send_keys(str(equation))

    # Отправляем заполненную форму
    button = browser.find_element(By.CSS_SELECTOR, ".btn")
    button.click()

    # Проверяем, что смогли зарегистрироваться
    # ждем загрузки страницы

    # находим элемент, содержащий текст

    # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()