import pytest
import allure
from pages.order_page import OrderPage
from pages.main_page import MainPage
from data import ORDER_DATA_1, ORDER_DATA_2


class TestOrder:
    @pytest.mark.parametrize('order_btn, name, last_name, address, station, phone, date, rent_day, color, comment',
                            [ORDER_DATA_1, ORDER_DATA_2], ids=['first_order', 'second_order'])

    @allure.title('Заполнение страницы заказа и проверка что появляется текст: Заказ оформлен, при успешном оформлении заказа')
    def test_scooter_order_succsessful(self, driver, order_btn, name, last_name, address, station, phone, date, rent_day, color, comment):

        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button(order_btn)

        order_page = OrderPage(driver)
        order_page.data_entry_first_step(name, last_name, address, station, phone)
        order_page.data_entry_sec_step(date, rent_day, color, comment)
        order_page.confirm_order()

        assert 'Заказ оформлен' in order_page.get_order_success_text()