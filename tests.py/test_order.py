import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import TestData

class TestOrder:
    @allure.title("Проверка успешного заказа самоката")
    @pytest.mark.parametrize(
        "user, click_order_btn",
        [
            (TestData.User_first, MainPage.click_top_order_button),
            (TestData.User_second, MainPage.click_middle_order_button)
        ]
    )
    def test_order_scooter_with_order_buttons_positive_flow(self, driver, user, click_order_btn):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open_main_page()
        main_page.close_cookie()
        click_order_btn(main_page)
        order_page.fill_first_form(user)
        order_page.fill_second_form(user)
        order_page.confirm_order()
        assert 'Заказ оформлен' in order_page.check_success_order()