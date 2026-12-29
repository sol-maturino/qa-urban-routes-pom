from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UrbanRoutesPage:
    # 1. Campo Desde
    from_location = (By.ID, 'from')

    # 2. Campo Hasta
    to_location = (By.ID, 'to')

    # 3. Tarifa Comfort
    comfort_tariff = (By.XPATH, '//div[contains(text(), "Comfort")]')

    # 4. Botón de pedir taxi
    request_taxi_button = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')

    # 5. Tarifa seleccionada
    selected_tariff = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')

    # 6. Abrir modal de teléfono
    phone_number_button = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')

    # 7. Campo de teléfono
    phone_number_input = (By.ID, 'phone')

    # 8. Botón Siguiente
    phone_next_button = (By.CSS_SELECTOR, '.full')

    # 9. Campo de código SMS
    sms_code_input = (By.ID, 'code')

    # 10. Botón Confirmar
    phone_confirm_button = (By.XPATH, '//button[contains(text(), "Confirmar")]')

    # 11. Teléfono guardado
    saved_phone_number = (By.CLASS_NAME, 'np-text')

    # 12. Abrir método de pago
    payment_method_button = (By.XPATH, '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')

    # 13. Botón Agregar tarjeta
    add_card_button = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')

    # 14. Número de tarjeta
    card_number_input = (By.ID, 'number')

    # 15. Código de tarjeta
    card_code_input = (By.XPATH, '//input[@class="card-input" and @id="code"]')

    # 16. Confirmar tarjeta
    card_confirm_button = (By.XPATH, '//button[contains(text(), "Agregar")]')

    # 17. Cerrar modal de pago
    close_payment_modal = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')

    # 18. Método de pago guardado
    saved_payment_method = (By.CLASS_NAME, 'pp-value-text')

    # 19. Comentario para el conductor
    comment_input = (By.ID, 'comment')

    # 20. Botón de manta y pañuelos
    blanket_and_tissues_button = (By.CLASS_NAME, 'switch')

    # 21. Estado de manta y pañuelos
    blanket_and_tissues_status = (By.CLASS_NAME, 'switch-input')

    # 22. Botón para sumar helados
    ice_cream_plus_button = (By.CLASS_NAME, 'counter-plus')

    # 23. Cantidad de helados
    ice_cream_count = (By.CLASS_NAME, 'counter-value')

    # 24. Botón para ordenar taxi
    order_taxi_button = (By.CLASS_NAME, 'smart-button-wrapper')

    # 25. Modal de búsqueda de automóvil
    car_search_modal = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver


    def enter_from_location(self, address):
        self.driver.find_element(*self.from_location).send_keys(address)

    def enter_to_location(self, address):
        self.driver.find_element(*self.to_location).send_keys(address)

    def get_from_location(self):
        return self.driver.find_element(*self.from_location).get_property("value")

    def get_to_location(self):
        return self.driver.find_element(*self.to_location).get_property("value")


    def click_request_taxi(self):
        self.driver.find_element(*self.request_taxi_button).click()

    def select_comfort_tariff(self):
        self.driver.find_element(*self.comfort_tariff).click()

    def get_selected_tariff(self):
        return self.driver.find_element(*self.selected_tariff).text


    def open_phone_modal(self):
        self.driver.find_element(*self.phone_number_button).click()

    def enter_phone_number(self, phone):
        self.driver.find_element(*self.phone_number_input).send_keys(phone)

    def click_phone_next(self):
        self.driver.find_element(*self.phone_next_button).click()

    def enter_sms_code(self, code):
        self.driver.find_element(*self.sms_code_input).send_keys(code)

    def confirm_phone_number(self):
        self.driver.find_element(*self.phone_confirm_button).click()

    def get_saved_phone_number(self):
        return self.driver.find_element(*self.saved_phone_number).text

    def open_payment_method(self):
        self.driver.find_element(*self.payment_method_button).click()


    def click_add_card(self):
        self.driver.find_element(*self.add_card_button).click()

    def enter_card_number(self, number):
        self.driver.find_element(*self.card_number_input).send_keys(number)

    def enter_card_code(self, code):
        self.driver.find_element(*self.card_code_input).send_keys(code)

    def confirm_card(self):
        self.driver.find_element(*self.card_confirm_button).click()

    def close_payment_method(self):
        self.driver.find_element(*self.close_payment_modal).click()

    def get_saved_payment_method(self):
        return self.driver.find_element(*self.saved_payment_method).text


    def enter_comment(self, comment):
        self.driver.find_element(*self.comment_input).send_keys(comment)

    def get_comment(self):
        return self.driver.find_element(*self.comment_input).get_property("value")


    def select_blanket_and_tissues(self):
        self.driver.find_element(*self.blanket_and_tissues_button).click()

    def get_blanket_and_tissues_status(self):
        return self.driver.find_element(*self.blanket_and_tissues_status).is_selected()


    def add_ice_cream(self, quantity):
        for i in range(quantity):
            self.driver.find_element(*self.ice_cream_plus_button).click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ice_cream_count).text

    def order_taxi(self):
        self.driver.find_element(*self.order_taxi_button).click()

    def is_car_search_modal_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.car_search_modal)
        ).is_displayed()