from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    CHECKOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Checkout']")
    CHECKOUT_COUNTRY_INPUT = (By.ID, "country")
    PRODUCT_ROW = (
        By.XPATH,
        "//table//tr[.//h4[normalize-space()='{product_name}']]",
    )

    def __init__(self, driver: WebDriver, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def proceed_to_checkout(self) -> None:
        checkout_button = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        self.driver.execute_script("arguments[0].click()", checkout_button)
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.CHECKOUT_COUNTRY_INPUT),
                message=f"Checkout form did not load at {self.driver.current_url}",
            )
        except TimeoutException as error:
            page_text = repr(self.driver.find_element(By.TAG_NAME, "body").text)
            browser_errors = self.driver.get_log("browser")
            raise TimeoutException(
                f"Checkout did not open at {self.driver.current_url}; "
                f"page text: {page_text}; browser logs: {browser_errors!r}"
            ) from error

    def assert_contains_product(self, product_name: str) -> None:
        product_row = (
            self.PRODUCT_ROW[0],
            self.PRODUCT_ROW[1].format(product_name=product_name),
        )
        page_text = repr(self.driver.find_element(By.TAG_NAME, "body").text)
        row = self.wait.until(
            EC.visibility_of_element_located(product_row),
            message=(
                f"Cart did not show {product_name!r} at {self.driver.current_url}; "
                f"page text: {page_text}"
            ),
        )
        assert product_name in row.text, (
            f"Expected cart to contain {product_name!r}; cart row was {row.text!r}"
        )
