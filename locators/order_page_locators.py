from selenium.webdriver.common.by import By


class OrderPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link__3D_hX')]") # Конструктор
    ORDER_FEED_BUTTON = (By.XPATH, "//a[@href='/feed']") # Лента заказов
    ASSEMBLE_THE_BURGER_PLACE = (By.XPATH, "//h1[text()='Соберите бургер']") # Соберите бургер
    ORDER_FEED_PLACE = (By.XPATH, "//a[@href='/feed' and @aria-current='page']") # Лента заказов
    PLACE_AND_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']") # Оформить заказ для авторизованного
    BUN_PLACE_BUTTON = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']") # Кнопка первой булки
    BUN_COUNTER = (By.XPATH, "//p[text()='2']") # Счетчик первой булки
    DETAIL_INGREDIENTS = (By.XPATH, "//h2[text()='Детали ингредиента']") # Деталка булки
    CLOSE_INFO_BUTTON = (By.XPATH, "//button[@type='button' and contains(@class, 'Modal_modal__close__TnseK')]") # Кнопка закрытия деталки булки
    DRAG_AND_DROP_PLACE = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket__29Cd7')]")
