import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from urls import Urls
from locators.switch_page_locators import SwitchPageLocators
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators


class TestSwitchPage:

    @allure.title("Проверка перехода на главную через логотип Самоката")
    def test_click_scooter_logo_returns_to_main_page(self, driver):
        """Проверка: при нажатии на логотип Самоката попадаешь на главную страницу"""
        driver.get(Urls.MAIN_PAGE)
        
        main_page = MainPage(driver)
        main_page.accept_cookie()
        
        # Переходим на страницу заказа чтобы уйти с главной
        main_page.created_order(MainPageLocators.order_button_up)
        
        # Кликаем на логотип Самоката
        scooter_logo = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(SwitchPageLocators.scooter_logo)
        )
        scooter_logo.click()
        
        # Проверяем, что вернулись на главную
        main_title = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SwitchPageLocators.title_main_page)
        )
        
        assert Urls.MAIN_PAGE in driver.current_url
        assert main_title.is_displayed()

    @allure.title("Проверка перехода на Дзен через логотип Яндекса")
    def test_click_yandex_logo_opens_dzen(self, driver):
        """Проверка: при нажатии на логотип Яндекса открывается Дзен в новом окне"""
        driver.get(Urls.MAIN_PAGE)
        
        main_page = MainPage(driver)
        main_page.accept_cookie()
        
        # Запоминаем текущее окно
        main_window = driver.current_window_handle
        
        # Кликаем на логотип Яндекса
        yandex_logo = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(SwitchPageLocators.dzen_logo)
        )
        yandex_logo.click()
        
        # Ждем открытия нового окна
        WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
        
        # Переключаемся на новое окно
        new_window = [window for window in driver.window_handles if window != main_window][0]
        driver.switch_to.window(new_window)
        
        # Ждем загрузки страницы Дзен
        WebDriverWait(driver, 15).until(
            EC.url_contains("dzen.ru")
        )
        
        # Проверяем, что это действительно Дзен
        dzen_url = driver.current_url
        dzen_logo = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SwitchPageLocators.logo_dzen_main_page)
        )
        
        assert "dzen.ru" in dzen_url
        assert dzen_logo.is_displayed()
        
        # Закрываем окно Дзена и возвращаемся к основному
        driver.close()
        driver.switch_to.window(main_window)