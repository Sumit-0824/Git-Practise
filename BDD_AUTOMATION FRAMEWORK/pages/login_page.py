from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    USER_ROLE = (
        By.XPATH,
        "//label[.//input[@type='radio' and @value='user']]",
    )
    ROLE_CONFIRMATION = (
        By.XPATH,
        "//div[@id='myModal' and contains(@class, 'show')]//button[normalize-space()='Okay']",
    )
    TERMS = (By.ID, "terms")
    SIGN_IN = (By.ID, "signInBtn")

    def __init__(self, driver: WebDriver, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        self.driver.get(url)
        self.wait.until(EC.visibility_of_element_located(self.USERNAME))

    def sign_in(self, username: str, password: str) -> None:
        role = self.wait.until(EC.element_to_be_clickable(self.USER_ROLE))
        role.click()
        self.wait.until(EC.element_to_be_clickable(self.ROLE_CONFIRMATION)).click()

        username_input = self.wait.until(
            EC.visibility_of_element_located(self.USERNAME)
        )
        username_input.send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)

        terms = self.driver.find_element(*self.TERMS)
        if not terms.is_selected():
            self.wait.until(EC.element_to_be_clickable(self.TERMS)).click()
            self.wait.until(
                lambda driver: driver.find_element(*self.TERMS).is_selected()
            )
        self.driver.find_element(*self.SIGN_IN).click()

        self.wait.until(EC.url_contains("/angularpractice/shop"))
