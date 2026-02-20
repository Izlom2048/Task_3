from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_FIELD = (By.XPATH, "//input[@type='text']")
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    ENTER_BUTTON = (By.XPATH, "//button[text()='Войти']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']") # Личный кабинет
    RECOVERY_BUTTON = (By.XPATH, "//a[@href='/forgot-password']") # Восстановить пароль
    RECOVERY_PLACE = (By.XPATH, "//h2[text()='Восстановление пароля']") # Поле "Восстановление пароля"
    OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']") # Оверлей для Mozilla
    RECOVERY_BUTTON_IN_MAIL = (By.XPATH, "//button[text()='Восстановить']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")
    PASSWORD_FIELD_ACTIVE = (By.XPATH, "//div[contains(@class, 'input') and contains(@class, 'input_status_active')]")
    SHOW_HIDE_PASSWORD_BUTTON = (By.CSS_SELECTOR, "svg[fill='#F2F2F3']")
    ENTER_PAGE = (By.XPATH, "//h2[text()='Вход']")
