from selenium.webdriver.common.by import By
# Для кого самокат 

class OrderPageLocators:
    
    STR_NAME = (By.XPATH, "//div//input[@placeholder='* Имя']")
    STR_LAST_NAME = (By.XPATH, "//div//input[@placeholder='* Фамилия']")
    STR_ADDRESS = (By.XPATH, "//div//input[@placeholder='* Адрес: куда привезти заказ']")
    STR_METRO = (By.XPATH, "//div//input[@placeholder='* Станция метро']")
    METRO_DROPDOWN_ITEM = (By.XPATH, "//button[.//div[text()='СТАНЦИЯ']]")
    STR_PHONE = (By.XPATH, "//div//input[@placeholder='* Телефон: на него позвонит курьер']")
    BTN_NEXT = (By.XPATH, "//div//button[text()='Далее']")

    #Про Аренду

    STR_DATE = (By.XPATH, "//div//input[@placeholder='* Когда привезти самокат']")
    STR_RENT = (By.XPATH, "//div[@class='Dropdown-placeholder']")
    DROP_DOWN_ARROW = (By.CLASS_NAME, 'Dropdown-arrow')

    #Выбор суток
    OPTIONS_DAYS_1 = (By.XPATH, "//div//div[text()='сутки']")
    OPTIONS_DAYS_2 = (By.XPATH, "//div//div[text()='двое суток']")
    OPTIONS_DAYS_3 = (By.XPATH, "//div//div[text()='трое суток']")
    OPTIONS_DAYS_4 = (By.XPATH, "//div//div[text()='четверо суток']")
    OPTIONS_DAYS_5 = (By.XPATH, "//div//div[text()='пятеро суток']")
    OPTIONS_DAYS_6 = (By.XPATH, "//div//div[text()='шестеро суток']")
    OPTIONS_DAYS_7 = (By.XPATH, "//div//div[text()='семеро суток']")

    CHECKBOX_COLOR_BLACK = (By.ID, 'black')
    CHECKBOX_COLOR_GREY = (By.ID, 'grey')

    STR_COMMENT = (By.XPATH, "//div//input[@placeholder='Комментарий для курьера']")

    BTN_BACK = (By.XPATH, "//div//button[text()='Назад']")
    BTN_ORDER = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")

    #Хотите оформить заказ?

    BTN_ORDER_NO = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Нет']")
    BTN_ORDER_YES = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Да']")


    #Заказ оформлен

    BTN_WATCH_STATUS = (By.XPATH, "//div//button[text()='Посмотреть статус']")
    ORDER_MODAL_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]") #Заказ оформлен

    #Заголовок второго экрана Про аренду

    RENT_HEADER = (By.XPATH, "//div[text()='Про аренду']")

    STATION_PREOBRAZHENSKAYA = (By.XPATH, "//button[.//div[normalize-space()='Преображенская площадь']]")
    STATION_SOKOLNIKI = (By.XPATH, "//button[.//div[normalize-space()='Сокольники']]")

    METRO_DROPDOWN_LIST = (By.CLASS_NAME, 'select-search__select')


