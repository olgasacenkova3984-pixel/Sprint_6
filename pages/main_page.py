import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from url import Urls

class MainPage(BasePage):
    @allure.step("Кликнуть на кнопку Заказать вверху страницы")
    def click_top_order_button(self):
        self.click_element(MainPageLocators.top_order_button)

    @allure.step("Кликнуть на кнопку Заказать внизу страницы")
    def click_middle_order_button(self):
        self.scroll_to_element(MainPageLocators.middle_order_button)
        self.wait_for_element_clickable(MainPageLocators.middle_order_button)
        self.click_element(MainPageLocators.middle_order_button)

    @allure.step("Кликнуть логотип Самокат")
    def click_logo_scooter(self):
        self.click_element(MainPageLocators.Logo_Scooter)

    @allure.step("Кликнуть логотип Яндекс")
    def click_logo_yandex(self):
        self.click_element(MainPageLocators.Logo_Yandex)

    @allure.step("Кликнуть вопрос из раздела Вопросы о важном")
    def click_faq(self, question_number):
        self.scroll_to_element(MainPageLocators.FAQ_QUESTIONS[question_number])
        self.wait_for_element_clickable(MainPageLocators.FAQ_QUESTIONS[question_number])
        self.click_element(MainPageLocators.FAQ_QUESTIONS[question_number])

    @allure.step("Посмотреть ответ из раздела Вопросы о важном")
    def get_faq_text_answers(self, answer_number):
        self.wait_for_element_visible(MainPageLocators.FAQ_ANSWERS[answer_number])
        return self.get_text_of_element(MainPageLocators.FAQ_ANSWERS[answer_number])

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_page(Urls.MAIN_URL)

    @allure.step("Проверить, что главная страница открыта")
    def is_main_page_opened(self):
        return self.get_current_url() == Urls.MAIN_URL

    @allure.step("Переключиться на Дзен и дождаться загрузки")
    def switch_to_dzen_and_wait(self):
        self.switch_to_another_tab()
        self.wait_for_url_to_contain("dzen.ru")

    @allure.step("Принять куки")
    def close_cookie(self):
        if self.is_element_visible(MainPageLocators.cookie_button):
            self.click_element(MainPageLocators.cookie_button)