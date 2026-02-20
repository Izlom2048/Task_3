from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    ORDER_FEED_PLACE = (By.XPATH, "//a[@href='/feed' and @aria-current='page1']")  # Лента заказов
    ORDER_CARD = (By.XPATH, "//li[@class='OrderHistory_listItem__2x95r mb-6']") # Карточка заказа
    ORDER_CONTAINER = (By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']") # Модалка заказа
    NUMBER_ORDER_PLACE = (By.XPATH, "//p[@class='text text_type_digits-default']")
    NUMBER_ORDER_COMPLETED_PLACE = (By.XPATH, "//p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']")
    NUMBER_ORDER_IN_PROGRESS_PLACE = (By.XPATH, "//li[@class='text text_type_digits-default mb-2']")
