from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def fill_info(self, firstname, lastname, postal):
        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys(firstname)
        self.driver.find_element(By.ID, "last-name").send_keys(lastname)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal)

    def click_continue(self):
        self.driver.find_element(By.ID, "continue").click()

    def click_finish(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()

    def get_confirmation_message(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        ).text