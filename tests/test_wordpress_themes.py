import pytest
from pages.home_page import HomePage
from pages.themes_page import ThemesPage

@pytest.mark.usefixtures("driver")
class TestWordPressThemes:

    def test_theme_search(self):
        self.driver.get("https://wordpress.org/")
        assert "WordPress" in self.driver.title

        home = HomePage(self.driver)
        home.hover_and_click_themes()

        themes = ThemesPage(self.driver)
        themes.search_theme("Astra")
        titles = themes.get_theme_titles()

        assert any("Astra" in title for title in titles), "Theme 'Astra' not found in results"