from pytest_bdd import given, scenario, then, when
from selenium.webdriver.remote.webdriver import WebDriver

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.shop_page import ShopPage


@scenario(
    "../features/checkout.feature",
    "Order the configured product for the configured delivery country",
)
def test_purchase_configured_product_for_configured_country() -> None:
    pass


@given("the demo login page is open")
def open_demo_login_page(driver: WebDriver, test_data: dict[str, str]) -> None:
    LoginPage(driver).open(test_data["url"])


@when("I sign in with the configured demo account")
def sign_in_with_demo_account(
    driver: WebDriver, test_data: dict[str, str]
) -> None:
    LoginPage(driver).sign_in(test_data["username"], test_data["password"])


@then("the product catalog is displayed")
def verify_product_catalog(driver: WebDriver) -> None:
    ShopPage(driver).assert_catalog_displayed()


@when("I find the configured product in the catalog")
def find_configured_product(driver: WebDriver, test_data: dict[str, str]) -> None:
    ShopPage(driver).assert_product_available(test_data["product"])


@when("I add the configured product to the cart")
def add_configured_product(driver: WebDriver, test_data: dict[str, str]) -> None:
    ShopPage(driver).add_product(test_data["product"])


@then("the cart contains the configured product")
def verify_cart_contains_product(
    driver: WebDriver, test_data: dict[str, str]
) -> None:
    ShopPage(driver).open_cart()
    CartPage(driver).assert_contains_product(test_data["product"])


@when("I proceed to checkout")
def proceed_to_checkout(driver: WebDriver) -> None:
    CartPage(driver).proceed_to_checkout()


@when("I search for the configured delivery country using its configured search text")
def search_configured_delivery_country(
    driver: WebDriver, test_data: dict[str, str]
) -> None:
    CheckoutPage(driver).search_country(test_data["country_search"])


@when("I select the configured delivery country")
def select_configured_delivery_country(
    driver: WebDriver, test_data: dict[str, str]
) -> None:
    CheckoutPage(driver).select_country(test_data["country"])


@when("I confirm the purchase")
def confirm_purchase(driver: WebDriver) -> None:
    CheckoutPage(driver).confirm_purchase()


@then("the order success confirmation is displayed")
def verify_order_success(driver: WebDriver) -> None:
    CheckoutPage(driver).assert_success_displayed()
