import allure
import pytest
from pages.main_page import MainPage
from url import Urls

class TestLogo:
    @allure.title("Проверка того, что нажатие на логотип Самоката возвращает на главную страницу")
    def test_click_logo_scooter_redirect_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.close_cookie()
        main_page.click_top_order_button()
        main_page.click_logo_scooter()
        assert main_page.is_main_page_opened()

    @allure.title("Проверка того, что нажатие на логотип Яндекса открывает Дзен в новой вкладке")
    def test_click_logo_yandex_redirect_to_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.close_cookie()
        main_page.click_logo_yandex()
        main_page.switch_to_dzen_and_wait()
        current_url = main_page.get_current_url()
        assert "dzen.ru" in current_url