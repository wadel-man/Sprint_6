from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def accept_cookies(self):
        self.click_to_element(MainPageLocators.COOKIE_BTN)

    def click_question(self, question_locator):
        self.scroll_to_element(question_locator)
        self.click_to_element(question_locator)


    def get_answer_text(self, answer_locator):
        return self.get_element_text(answer_locator)
        

    def order_btn_on_top_click(self):
        self.click_to_element(MainPageLocators.ORDER_BTN_ON_TOP)

    def order_btn_on_bottom_click(self):
        self.scroll_to_element(MainPageLocators.ORDER_BTN_ON_BOTTOM)
        self.click_to_element(MainPageLocators.ORDER_BTN_ON_BOTTOM)

    def click_logo_yandex(self):
        self.click_to_element(MainPageLocators.LOGO_YANDEX)

    def click_logo_scooter(self):
        self.click_to_element(MainPageLocators.LOGO_SCOOTER)
