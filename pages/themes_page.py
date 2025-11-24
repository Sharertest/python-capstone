from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class ThemesPage:
    def __init__(self, driver):
        self.driver = driver
        self.search_input = (By.XPATH, "//input[@name=\"s\" and @type=\"search\" and @id =\"wp-block-search__input-8\"]")
        self.theme_titles = (By.XPATH, "//h2[contains(text(),\"Astra\")]")

    def search_theme(self, theme_name):
        search_box = self.driver.find_element(*self.search_input)
        search_box.clear()
        search_box.send_keys(theme_name)
        search_box.send_keys(Keys.RETURN)

    def get_theme_titles(self):
        return [el.text for el in self.driver.find_elements(*self.theme_titles)]