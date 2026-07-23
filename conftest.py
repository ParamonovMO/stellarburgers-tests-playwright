import os
from collections.abc import Generator
import allure
import pytest
from playwright.sync_api import Page, sync_playwright

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from data.urls import Urls
from helpers.user_data import PersonalData, IncorrectPersonalData


@pytest.fixture()
def page() -> Generator[Page, None, None]:
    """
    Фикстура для создания страницы браузера.

    - Локально: запускает браузер с графическим интерфейсом.
    - В CI: автоматически включает headless-режим.
    - Открывает браузер Chromium с разрешением 1920x1080.
    - Переходит на главную страницу сервиса.

    :yield: экземпляр Playwright Page.
    """
    with allure.step("Открыть браузер и перейти на главную страницу"):
        with sync_playwright() as p:
            headless = os.getenv("CI") == "true"
            browser = p.chromium.launch(headless=headless)
            context = browser.new_context(viewport={"width": 1920, "height": 1080})
            page = context.new_page()
            page.goto(Urls.MAIN_URL)
            yield page
            context.close()
            browser.close()


@pytest.fixture
def main_page(page: Page) -> MainPage:
    """
    Фикстура для создания экземпляра главной страницы.

    :param page: экземпляр Playwright Page.
    :return: объект MainPage.
    """
    return MainPage(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """
    Фикстура для создания экземпляра страницы авторизации.

    :param page: экземпляр Playwright Page.
    :return: объект LoginPage.
    """
    return LoginPage(page)


@pytest.fixture
def profile_page(page: Page) -> ProfilePage:
    """
    Фикстура для создания экземпляра страницы профиля.

    :param page: экземпляр Playwright Page.
    :return: объект ProfilePage.
    """
    return ProfilePage(page)


@pytest.fixture
def auth_correct_user_data(main_page: MainPage, login_page: LoginPage) -> None:
    """
    Фикстура, выполняющая авторизацию под действующим пользователем через UI.

    Использует корректные данные из PersonalData.
    После входа ожидает перенаправления на главную страницу.

    :param main_page: фикстура главной страницы.
    :param login_page: фикстура страницы авторизации.
    """
    with allure.step('Авторизация под действующим пользователем'):
        assert PersonalData.USER_EMAIL is not None, "USER_EMAIL не задан в .env"
        assert PersonalData.USER_PASSWORD is not None, "USER_PASSWORD не задан в .env"
        main_page.login_btn_click()
        login_page.login(
            PersonalData.USER_EMAIL,
            PersonalData.USER_PASSWORD
        )
        main_page.wait_for_url(Urls.MAIN_URL)


@pytest.fixture
def auth_incorrect_user_data(main_page: MainPage, login_page: LoginPage) -> None:
    """
    Фикстура, выполняющая попытку авторизации с неверными данными.

    Использует некорректные данные из IncorrectPersonalData.
    Ожидается, что пользователь останется на странице авторизации с сообщением об ошибке.

    :param main_page: фикстура главной страницы.
    :param login_page: фикстура страницы авторизации.
    """
    with allure.step('Попытка авторизации под неверными учетными данными'):
        main_page.login_btn_click()
        login_page.login(
            IncorrectPersonalData.USER_EMAIL,
            IncorrectPersonalData.USER_PASSWORD
        )
