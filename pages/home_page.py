from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.download_menu = (By.XPATH, "//a[contains(text(), 'Get started')]")
        self.extend_link = (By.XPATH, "//span[contains (text(),'Extend')]")
        self.themes_link = (By.XPATH, "//a[contains(text(), 'Themes')]")

    def hover_and_click_themes(self):
        actions = ActionChains(self.driver)
        download_element = self.driver.find_element(*self.download_menu)
        actions.move_to_element(download_element).perform()
        self.driver.find_element(*self.extend_link).click()
        self.driver.find_element(*self.themes_link).click()