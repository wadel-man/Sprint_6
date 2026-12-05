import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step('Принимаем куки')
    def accept_cookies(self):
        self.click_to_element(MainPageLocators.COOKIE_BTN)

    @allure.step('Кликаем на вопрос')
    def click_question(self, question_locator):
        self.scroll_to_element(question_locator)
        self.click_to_element(question_locator)

    @allure.step('Получаем текст вопроса')
    def get_answer_text(self, answer_locator):
        return self.get_element_text(answer_locator)
        
    @allure.step('Кликаем на кнопку заказать вверху')
    def order_btn_on_top_click(self):
        self.click_to_element(MainPageLocators.ORDER_BTN_ON_TOP)

    @allure.step('Кликааем на кнопку заказать внизу')
    def order_btn_on_bottom_click(self):
        self.scroll_to_element(MainPageLocators.ORDER_BTN_ON_BOTTOM)
        self.click_to_element(MainPageLocators.ORDER_BTN_ON_BOTTOM)

    @allure.step('Кликаем на лого яндекс')
    def click_logo_yandex(self):
        self.click_to_element(MainPageLocators.LOGO_YANDEX)

    @allure.step('Кликаем на лого самокат')
    def click_logo_scooter(self):
        self.click_to_element(MainPageLocators.LOGO_SCOOTER)

    @allure.step('Скроллит к кнопке заказа и кликает на неё')
    def click_order_button(self, order_btn):
        self.scroll_to_element(order_btn)
        self.click_to_element(order_btn)
