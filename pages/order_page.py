import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Выбрать станцию метро")
    def select_metro_station(self, station_name):
        self.send_keys_to_element(OrderPageLocators.station_field, station_name)
        self.wait_for_element_visible(OrderPageLocators.station_list)
        stations = self.driver.find_elements(*OrderPageLocators.station_list)
        stations[0].click()

    @allure.step("Выбрать срок аренды")
    def select_rental_period(self, period_name):
        period_locators = {
            "сутки": OrderPageLocators.period_of_rent_1_day,
            "двое суток": OrderPageLocators.period_of_rent_2_days
        }
        self.click_element(OrderPageLocators.period_of_rent)
        self.click_element(period_locators[period_name])

    @allure.step("Выбрать цвет самоката")
    def select_scooter_color(self, color_name):
        color_locators = {
            "black": OrderPageLocators.colour_black,
            "grey": OrderPageLocators.colour_grey
        }
        self.click_element(color_locators[color_name])

    @allure.step("Заполнить первую страницу формы заказа Для кого самокат")
    def fill_first_form(self, data):
        self.wait_for_element_visible(OrderPageLocators.name_field)
        self.send_keys_to_element(OrderPageLocators.name_field, data["name"])
        self.send_keys_to_element(OrderPageLocators.surname_field, data["surname"])
        self.send_keys_to_element(OrderPageLocators.address_field, data["address"])
        self.select_metro_station(data["metro_station"])
        self.send_keys_to_element(OrderPageLocators.phone_field, data["phone"])
        self.click_element(OrderPageLocators.next_button)

    @allure.step("Заполнить вторую страницу формы заказа Про аренду")
    def fill_second_form(self, data):
        self.send_keys_to_element(OrderPageLocators.date_input, data["delivery_date"])
        self.click_element(OrderPageLocators.header_order)
        self.select_rental_period(data["rental_period"])
        self.select_scooter_color(data["scooter_color"])
        self.send_keys_to_element(OrderPageLocators.comment_field, data["comment"])
        self.click_element(OrderPageLocators.order_button)

    @allure.step("Нажать Да для подтверждения заказа")
    def confirm_order(self):
        self.click_element(OrderPageLocators.confirm_button)

    @allure.step("Проверить появление сообщения об успешном заказе")
    def check_success_order(self):
        return self.get_text_of_element(OrderPageLocators.screen_success)