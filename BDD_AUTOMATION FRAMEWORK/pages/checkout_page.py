from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    COUNTRY_INPUT = (By.ID, "country")
    TERMS = (By.ID, "checkbox2")
    TERMS_LABEL = (By.CSS_SELECTOR, "label[for='checkbox2']")
    PURCHASE = (By.CSS_SELECTOR, "input[type='submit'][value='Purchase']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success")

    def __init__(self, driver: WebDriver, timeout: int = 20) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def search_country(self, search_text: str) -> None:
        page_text = repr(self.driver.find_element(By.TAG_NAME, "body").text)
        checkout_state = (
            f"Checkout country input was not visible at {self.driver.current_url}; "
            f"page text: {page_text}"
        )
        country_input = self.wait.until(
            EC.visibility_of_element_located(self.COUNTRY_INPUT),
            message=checkout_state,
        )
        country_input.clear()
        country_input.send_keys(search_text)
        try:
            self.wait.until(
                lambda driver: driver.find_element(
                    *self.COUNTRY_INPUT
                ).get_attribute("value")
                == search_text
            )
        except TimeoutException:
            self.driver.execute_script(
                """
                const input = arguments[0];
                const searchText = arguments[1];
                input.focus();
                input.value = searchText;
                input.dispatchEvent(new Event("input", { bubbles: true }));
                for (const key of searchText) {
                    input.dispatchEvent(new KeyboardEvent("keyup", {
                        key,
                        bubbles: true
                    }));
                }
                """,
                country_input,
                search_text,
            )
            self.wait.until(
                lambda driver: driver.find_element(
                    *self.COUNTRY_INPUT
                ).get_attribute("value")
                == search_text
            )

    def select_country(self, country: str) -> None:
        country_option = (By.LINK_TEXT, country)
        page_text = repr(self.driver.find_element(By.TAG_NAME, "body").text)
        option = self.wait.until(
            EC.element_to_be_clickable(country_option),
            message=f"Country option {country!r} was not available; page text: {page_text}",
        )
        self.driver.execute_script("arguments[0].click()", option)
        self.wait.until(
            lambda driver: driver.find_element(*self.COUNTRY_INPUT).get_attribute(
                "value"
            )
            == country
        )

    def confirm_purchase(self) -> None:
        terms = self.driver.find_element(*self.TERMS)
        if not terms.is_selected():
            terms_label = self.wait.until(
                EC.element_to_be_clickable(self.TERMS_LABEL)
            )
            self.driver.execute_script("arguments[0].click()", terms_label)
            self.wait.until(
                lambda driver: driver.find_element(*self.TERMS).is_selected()
            )
        purchase_button = self.wait.until(
            EC.element_to_be_clickable(self.PURCHASE)
        )
        self.driver.execute_script("arguments[0].click()", purchase_button)

    def assert_success_displayed(self) -> None:
        message = self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        )
        assert "Success! Thank you!" in message.text, (
            f"Unexpected order confirmation: {message.text!r}"
        )
