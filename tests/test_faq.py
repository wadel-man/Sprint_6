import pytest
import allure
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from data import ANSWER_TEXT_0, ANSWER_TEXT_1, ANSWER_TEXT_2, ANSWER_TEXT_3, ANSWER_TEXT_4, ANSWER_TEXT_5, ANSWER_TEXT_6, ANSWER_TEXT_7

class TestFaq:

    @pytest.mark.parametrize('question_locator, answer_locator, expected_text', [
        (MainPageLocators.QUESTION_0, MainPageLocators.ANSWER_0, ANSWER_TEXT_0),
        (MainPageLocators.QUESTION_1, MainPageLocators.ANSWER_1, ANSWER_TEXT_1),
        (MainPageLocators.QUESTION_2, MainPageLocators.ANSWER_2, ANSWER_TEXT_2),
        (MainPageLocators.QUESTION_3, MainPageLocators.ANSWER_3, ANSWER_TEXT_3),
        (MainPageLocators.QUESTION_4, MainPageLocators.ANSWER_4, ANSWER_TEXT_4),
        (MainPageLocators.QUESTION_5, MainPageLocators.ANSWER_5, ANSWER_TEXT_5),
        (MainPageLocators.QUESTION_6, MainPageLocators.ANSWER_6, ANSWER_TEXT_6),
        (MainPageLocators.QUESTION_7, MainPageLocators.ANSWER_7, ANSWER_TEXT_7),
        ])

    @allure.title('Проверка, что текст вопроса соответствует ожидаемому')
    def test_faq_answer_text_matches_expected(self, driver, question_locator, answer_locator, expected_text):
        main_page = MainPage(driver)
        main_page.accept_cookies()

        main_page.click_question(question_locator)
        assert main_page.get_answer_text(answer_locator) == expected_text
