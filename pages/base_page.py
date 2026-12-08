from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class BasePage:
    def __init__(self, driver):
        self.driver = driver


    def find_element_with_wait(self, locator):
        return WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(locator))


    def click_to_element(self, locator):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(locator)).click()


    def send_keys_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)
       


    def get_element_text(self, locator):
        return self.find_element_with_wait(locator).text


    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)


    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])


    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, url_part):
        WebDriverWait(self.driver, 10).until(expected_conditions.url_contains(url_part))


    def scroll_and_click_hidden_element(self, locator):
        element = WebDriverWait(self.driver, 15).until(
        expected_conditions.visibility_of_element_located(locator)
        )
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.click()

