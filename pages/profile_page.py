import allure
from pages.base_page import BasePage
from locators.locators import ProfilePageLocators
from data.urls import Urls


class ProfilePage(BasePage):
    """Класс для работы со страницей профиля."""

    @allure.step('Проверка отображения формы личного кабинета')
    def check_personal_area_form(self) -> bool:
        """
        Проверяет, отображается ли форма личного кабинета.

        :return: True, если форма видна, иначе False.
        """
        return self.is_element_visible(ProfilePageLocators.profile_form)

    @allure.step('Проверка текущего URL страницы профиля')
    def check_correct_url(self) -> bool:
        """
        Проверяет, соответствует ли текущий URL странице профиля.

        :return: True, если URL совпадает, иначе False.
        """
        return self.check_url(Urls.PROFILE_URL)

    @allure.step('Клик по кнопке "Выход"')
    def logout_btn_click(self) -> None:
        """Выполняет клик по кнопке 'Выход'."""
        self.click(ProfilePageLocators.exit_btn)
