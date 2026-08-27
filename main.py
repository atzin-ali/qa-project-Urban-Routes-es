import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    comfort_rate_button = (By.XPATH, ".//div[@class='tcard-title' and text()='Comfort']")
    comfort_rate_title = (By.XPATH, ".//div[@class='tcard-title' and text()='Comfort']")
    request_taxi_button = (By.CSS_SELECTOR, "button.round")
    phone_button = (By.CSS_SELECTOR, ".np-text")
    phone_input = (By.ID, "phone")
    next_button = (By.XPATH, ".//button[@type='submit' and text()='Siguiente']")
    code_input = (By.ID, "code")
    confirm_button = (By.XPATH, ".//button[@type='submit' and text()='Confirmar']")
    payment_button = (By.CSS_SELECTOR, ".pp-button.filled")
    add_card_button = (By.CSS_SELECTOR, ".pp-plus")
    card_number_input = (By.CSS_SELECTOR, "input.card-input[placeholder='1234 4321 1408']")
    card_code_input = (By.CSS_SELECTOR, "input.card-input[placeholder='12']")
    add_card_link_button = (By.XPATH, ".//button[@type='submit' and text()='Agregar']")
    card_added_label = (By.CSS_SELECTOR, ".pp-title")
    card_added_checkbox = (By.ID, "card-1")
    close_payment_button = (By.XPATH, ".//div[contains(@class,'section')][.//div[@class='head' and text()='Método de pago']]//button[contains(@class,'close-button')]")
    comment_input = (By.ID, "comment")
    blanket_switch = (By.XPATH, ".//div[@class='r-sw-container'][.//div[text()='Manta y pañuelos']]//span[@class='slider round']")
    blanket_checkbox = (By.XPATH, ".//div[@class='r-sw-container'][.//div[text()='Manta y pañuelos']]//input[@type='checkbox']")
    ice_cream_plus = (By.XPATH, ".//div[contains(@class,'r-counter-container')][.//div[@class='r-counter-label' and text()='Helado']]//div[@class='counter-plus']")
    ice_cream_count = (By.XPATH,".//div[contains(@class,'r-counter-container')][.//div[@class='r-counter-label' and text()='Helado']]//div[@class='counter-value']")
    smart_button = (By.CSS_SELECTOR, "button.smart-button")
    order_header_title = (By.CSS_SELECTOR, ".order-header-title")


    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_request_taxi_button(self):
        WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(self.request_taxi_button)
        ).click()

    def select_comfort_rate(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.comfort_rate_button)
        ).click()

    def get_comfort_rate(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.comfort_rate_title)
        ).text

    def click_phone_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.phone_button)
        ).click()

    def enter_phone_number(self, phone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.phone_input)
        ).send_keys(phone_number)

    def click_next_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.next_button)
        ).click()

    def enter_phone_code(self, code):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.code_input)
        ).send_keys(code)

    def click_confirm_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.confirm_button)
        ).click()

    def get_phone_number(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.text_to_be_present_in_element(
                self.phone_button, data.phone_number
            )
        )

    def click_payment_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.payment_button)
        ).click()

    def click_add_card_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_button)
        ).click()

    def enter_card_number(self, card_number):
        field = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.card_number_input)
        )
        field.click()
        field.send_keys(card_number)
        field.send_keys(Keys.TAB)

    def enter_card_code(self, card_code):
        field = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.card_code_input)
        )
        field.click()
        field.send_keys(card_code)


    def click_add_card_link_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_link_button)
        ).click()

    def get_card_number(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.card_added_checkbox)
        )

    def close_payment_modal(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.close_payment_button)
        ).click()

    def enter_message_for_driver(self, message):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.comment_input)
        ).send_keys(message)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.comment_input).get_property('value')

    def select_blanket_and_tissues(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.blanket_switch)
        ).click()

    def select_two_ice_creams(self):
        button = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.ice_cream_plus)
        )
        button.click()
        button.click()

    def click_smart_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.smart_button)
        ).click()

    def wait_for_driver_info(self):
        # Driver search timer takes around 40 seconds, so we set a 60s timeout
        return WebDriverWait(self.driver, 60).until(
            expected_conditions.visibility_of_element_located(self.order_header_title)
        )

class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance':'ALL'})
        cls.driver = webdriver.Chrome(service=Service(), options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to


    def test_select_comfort_rate(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_rate()
        assert routes_page.get_comfort_rate() == 'Comfort'

    def test_fill_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_phone_button()
        routes_page.enter_phone_number(data.phone_number)
        routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        routes_page.enter_phone_code(code)
        routes_page.click_confirm_button()
        assert routes_page.get_phone_number() is True

    def test_add_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_payment_button()
        routes_page.click_add_card_button()
        routes_page.enter_card_number(data.card_number)
        routes_page.enter_card_code(data.card_code)
        routes_page.driver.find_element(*routes_page.card_number_input).click()
        routes_page.click_add_card_link_button()
        assert routes_page.get_card_number() is not None
        routes_page.close_payment_modal()

    def test_enter_message_for_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.enter_message_for_driver(data.message_for_driver)
        assert routes_page.get_message_for_driver() == data.message_for_driver

    def test_select_blanket_and_tissues(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.select_blanket_and_tissues()
        assert self.driver.find_element(*routes_page.blanket_checkbox).is_selected()

    def test_select_two_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.select_two_ice_creams()
        assert routes_page.driver.find_element(*routes_page.ice_cream_count).text == "2"

    def test_order_taxi(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_smart_button()
        assert routes_page.driver.find_element(*routes_page.order_header_title).is_displayed()

    def test_wait_for_driver_info(self):
        routes_page = UrbanRoutesPage(self.driver)
        driver_header = routes_page.wait_for_driver_info()
        import time
        time.sleep(10)
        assert driver_header.is_displayed()


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
