import allure
import time
from selenium.common.exceptions import ElementClickInterceptedException
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    # принимаем куки
    @allure.step('Принимаем Куки')
    def accept_cookie(self):
        return self.click_to_element(MainPageLocators.button_cookie)

    # кликаем по кнопке Заказать вверху страницы
    @allure.step('Кликаем по кнопке Заказать вверху страницы')
    def click_for_order_button_up(self):
        return self.click_to_element(MainPageLocators.order_button_up)

    # прокручиваем страницу вниз до кнопки Заказать
    @allure.step('Прокручиваем страницу вниз до кнопки Заказать')
    def scroll_for_order_button_down(self):
        button_order_finish = self.find_element_with_wait(MainPageLocators.order_button_down)
        self.scroll_for_element(button_order_finish)

    # кликаем по кнопке Заказать внизу страницы (ИСПРАВЛЕННЫЙ - метод 6)
    @allure.step('Кликаем по кнопке Заказать внизу страницы')
    def click_for_order_button_down(self):
        # Находим элемент
        element = self.find_element_with_wait(MainPageLocators.order_button_down)
        
        # Прокручиваем к самому низу
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        
        # Кликаем через JavaScript (надежнее всего)
        self.driver.execute_script("arguments[0].click();", element)
        return True

    # создание заказа (ИСПРАВЛЕННЫЙ - метод 6)
    def created_order(self, button):
        # Находим элемент по переданному локатору
        element = self.find_element_with_wait(button)
        
        # Кликаем через JavaScript
        self.driver.execute_script("arguments[0].click();", element)
        return True

    @allure.step('Прокручиваем страницу до последнего вопроса')
    def scroll_for_question_block(self):
        last_question = self.find_element_with_wait(MainPageLocators.question_locator_for_scroll)
        return self.scroll_for_element(last_question)

    # кликаем по стрелочке Вопроса (ИСПРАВЛЕННЫЙ - метод 6)
    @allure.step('Клик на Вопрос')
    def click_for_question(self, question_id):
        locator_question = self.format_locators(MainPageLocators.question_locator, question_id)
        
        # Прокручиваем к блоку вопросов
        self.scroll_for_question_block()
        
        # Находим элемент вопроса
        element = self.find_element_with_wait(locator_question)
        
        # Дополнительная прокрутка к конкретному вопросу
        self.scroll_for_element(element)
        
        # Пауза для стабильности
        time.sleep(1)
        
        # Всегда используем JavaScript клик для надежности
        self.driver.execute_script("arguments[0].click();", element)
        print(f"Использован JS клик для вопроса {question_id}")

    @allure.step('Получение ответа на Вопрос')
    def get_answer_text(self, question_id):
        locator_answer = self.format_locators(MainPageLocators.answer_locator, question_id)
        self.scroll_for_question_block()
        return self.get_text_from_element(locator_answer)

    @allure.step('Проверяем ответ на Вопрос')
    def check_answer_for_question(self, question_id):
        self.click_for_question(question_id)
        time.sleep(1)  # Даем время для отображения ответа
        return self.get_answer_text(question_id)