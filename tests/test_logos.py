import allure
from pages.main_page import MainPage
from data import BASE_URL


class TestLogos:
    @allure.title('Проверка, что переход со страницы заказа по клику на логотип Самокат осуществляется')
    def test_redirect_from_order_from_for_scooter(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.order_btn_on_top_click()

        main_page.click_logo_scooter()

        assert main_page.get_current_url() == BASE_URL

    @allure.title('Проверка, что при клике на логотип Яндекса открывается Яндекс дзен')
    def test_redirect_from_main_page_to_yandex_logo_successful(self, driver):

        main_page = MainPage(driver)
        main_page.click_logo_yandex()
        main_page.switch_to_new_window()
        main_page.wait_for_url_contains('dzen.ru')

        assert 'dzen.ru' in main_page.get_current_url()




    



