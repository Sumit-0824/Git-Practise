from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ShopPage:
    CATALOG_HEADING = (By.XPATH, "//h1[normalize-space()='Shop Name']")
    CART_LINK = (By.CSS_SELECTOR, "a.nav-link.btn.btn-primary")

    def __init__(self, driver: WebDriver, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def assert_catalog_displayed(self) -> None:
        self.wait.until(EC.visibility_of_element_located(self.CATALOG_HEADING))

    def _product_card_locator(self, product_name: str) -> tuple[str, str]:
        return (
            By.XPATH,
            f"//div[contains(@class, 'card')][.//h4/a[normalize-space()='{product_name}']]",
        )

    def assert_product_available(self, product_name: str) -> None:
        self.wait.until(
            EC.visibility_of_element_located(
                self._product_card_locator(product_name)
            )
        )

    def add_product(self, product_name: str) -> None:
        card = self.wait.until(
            EC.visibility_of_element_located(
                self._product_card_locator(product_name)
            )
        )
        self.wait.until(
            lambda _: card.find_element(By.XPATH, ".//h4/a").text.strip()
            == product_name
        )
        card.find_element(By.XPATH, ".//button").click()
        self.wait.until(
            lambda driver: "( 1 )"
            in driver.find_element(*self.CART_LINK).text
        )

    def open_cart(self) -> None:
        cart_link = self.wait.until(EC.element_to_be_clickable(self.CART_LINK))
        self.driver.execute_script("arguments[0].click()", cart_link)
