from selenium.webdriver.common.by import By

class OrderPageLocators:

    # Страница 1 Формы заказа "Для кого самокат"
    name_field = (By.XPATH, "//input[@placeholder='* Имя']") # поле Имя
    surname_field = (By.XPATH, "//input[@placeholder='* Фамилия']") # поле Фамилия
    address_field = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']") # поле Адрес
    station_field = (By.XPATH, "//input[@placeholder='* Станция метро']") # поле Станция метро
    station_list = (By.XPATH, "//div[@class='select-search__select']//li") # выпадающий список Станций метро
    phone_field = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']") # поле Телефон
    next_button = (By.XPATH, "//button[text()='Далее']") # кнопка Далее

    # Страница 2 формы заказа "Про аренду"
    header_order = (By.XPATH, "//div[text()='Про аренду']") # заголовок страницы 2 формы оформления заказа "Про аренду"
    date_input = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']") # поле Дата доставки
    period_of_rent = (By.XPATH, "//div[@class='Dropdown-control']") # поле Срок аренды
    period_of_rent_1_day = (By.XPATH, "//div[text()='сутки']") # выбор Срок аренды на сутки
    period_of_rent_2_days = (By.XPATH, "//div[text()='двое суток']") # выбор Срок аренды на двое суток
    colour_black = (By.ID, "black") # чекбокс Цвет чёрный жемчуг
    colour_grey = (By.ID, "grey") # чекбокс Цвет серая безысходность
    comment_field = (By.XPATH, "//input[@placeholder='Комментарий для курьера']") # поле Комментарий
    order_button = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']") # кнопка Заказать
    confirm_button = (By.XPATH, "//button[text()='Да']") # кнопка Да
    screen_success = (By.XPATH, './/div[@class = "Order_Modal__YZ-d3"]') # окно Заказ оформлен