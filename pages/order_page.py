import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators



class OrderPage(BasePage):
    @allure.step('Заполняем поле Имя')
    def set_name(self, name):
        self.send_keys_to_element(OrderPageLocators.STR_NAME, name)

    @allure.step('Заполняем поле Фамилия')
    def set_last_name(self, last_name):
        self.send_keys_to_element(OrderPageLocators.STR_LAST_NAME, last_name)

    @allure.step('Заполняем поле адрес')
    def set_address(self, address):
        self.send_keys_to_element(OrderPageLocators.STR_ADDRESS, address)

    @allure.step('Выбираем станцию')
    def select_station(self, station):
        self.scroll_to_element(OrderPageLocators.STR_METRO)
        self.click_to_element(OrderPageLocators.STR_METRO)
        self.find_element_with_wait(OrderPageLocators.METRO_DROPDOWN_LIST)
        self.send_keys_to_element(OrderPageLocators.STR_METRO, station)

        locator = OrderPageLocators.METRO_DROPDOWN_ITEM
        xpath = locator[1].replace('СТАНЦИЯ', station)
        new_locator = (By.XPATH, xpath)
        self.scroll_and_click_hidden_element(new_locator)

    @allure.step('Заполняем поле телефона')
    def set_phone(self, phone):
        self.send_keys_to_element(OrderPageLocators.STR_PHONE, phone)

    @allure.step('Кликаем по кнопке далее')
    def click_next_button(self):
        self.click_to_element(OrderPageLocators.BTN_NEXT)

    @allure.step('Создаём первый шаг') #Шаг 1
    def data_entry_first_step(self, name, last_name, address, station, phone):
        self.set_name(name)
        self.set_last_name(last_name)
        self.set_address(address)
        self.select_station(station)
        self.set_phone(phone)
        self.click_next_button()

    @allure.step('Выбираем дату для прибытия самоката')
    def set_date_scooter_arrival(self, date):
        self.send_keys_to_element(OrderPageLocators.STR_DATE, date)
        self.click_to_element(OrderPageLocators.RENT_HEADER)

    @allure.step('Заполняем время аренды самоката')
    def set_rent_day(self, rent_day):
        self.click_to_element(OrderPageLocators.STR_RENT)
        self.click_to_element(rent_day)

    @allure.step('Выбираем цвет самоката')
    def select_color_scooter(self, color):
        self.click_to_element(color)
   
    @allure.step('Заполняем поле комментарий')
    def set_comment(self, comment):
        self.send_keys_to_element(OrderPageLocators.STR_COMMENT, comment)

    @allure.step('Кликаем по кнопке заказать')
    def click_order_btn(self):
        self.click_to_element(OrderPageLocators.BTN_ORDER)

     #Шаг 2
    @allure.step('Создаём второй шаг')
    def data_entry_sec_step(self, date, rent_day, color, comment):
        self.set_date_scooter_arrival(date)
        self.set_rent_day(rent_day)
        self.select_color_scooter(color)
        self.set_comment(comment)
        self.click_order_btn()



    @allure.step('Подтверждение заказа')
    def confirm_order(self):
        self.click_to_element(OrderPageLocators.BTN_ORDER_YES)

    @allure.step('Получаем тект подтверждения заказа')     
    def get_order_success_text(self):
        return self.get_element_text(OrderPageLocators.ORDER_MODAL_HEADER)

        





