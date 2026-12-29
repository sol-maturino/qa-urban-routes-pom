import helpers
import data
from selenium import webdriver
from  helpers import is_url_reachable
from pages import UrbanRoutesPage
from helpers import retrieve_phone_code

class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
            # no modificar
            # Revisa que la URL no ha expirado antes de abrir el navegador
            if not helpers.is_url_reachable(data.URBAN_ROUTES_URL):
                raise Exception("Cannot connect to Urban Routes. Check the server is on and still running")
            print("Connected to the Urban Routes server")
            from selenium.webdriver import DesiredCapabilities
            capabilities = DesiredCapabilities.CHROME
            capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
            cls.driver = webdriver.Chrome()
            cls.page = UrbanRoutesPage(cls.driver)
            cls.driver.implicitly_wait(5)
            cls.driver.get(data.URBAN_ROUTES_URL)

    def test_set_route(self):
        self.page.enter_from_location(data.ADDRESS_FROM)
        self.page.enter_to_location(data.ADDRESS_TO)

        assert self.page.get_from_location() == data.ADDRESS_FROM
        assert self.page.get_to_location() == data.ADDRESS_TO
    def test_select_plan (self):

        self.page.click_request_taxi()
        self.page.select_comfort_tariff()
        assert self.page.get_selected_tariff() == "Comfort"

    def test_fill_phone_number(self):
        self.page.open_phone_modal()
        self.page.enter_phone_number(data.PHONE_NUMBER)
        self.page.click_phone_next()
        code = retrieve_phone_code(self.driver)
        self.page.enter_sms_code(code)
        self.page.confirm_phone_number()
        assert self.page.get_saved_phone_number() == data.PHONE_NUMBER

    def test_fill_card(self):
        self.page.open_payment_method()
        self.page.click_add_card()
        self.page.enter_card_number(data.CARD_NUMBER)
        self.page.enter_card_code(data.CARD_CODE)
        self.page.confirm_card()
        self.page.close_payment_method()
        assert self.page.get_saved_payment_method() == "Tarjeta"

    def test_comment_for_driver(self):
        self.page.enter_comment(data.MESSAGE_FOR_DRIVER)
        assert self.page.get_comment() == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        self.page.select_blanket_and_tissues()
        assert self.page.get_blanket_and_tissues_status()

    def test_order_two_ice_creams(self):
        self.page.add_ice_cream(2)
        assert self.page.get_ice_cream_count() == "2"

    def test_car_search_modal_appearance(self):
        self.page.order_taxi()
        assert self.page.is_car_search_modal_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()