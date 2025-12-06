import pytest  # Импорт pytest для создания фикстур
# Импорт классов страниц:
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_information_page import CheckoutYourInfoPage
from pages.chekout_overview import CheckoutOverviewPage
from data.credentials import Credentials


# Базовый класс для тестов
class BaseTest:
    @pytest.fixture(autouse=True)     # Фикстура, которая автоматически запускается для каждого теста
    def setup_method(self, driver , request):    # создание сетап метода , который ринимает драйвер и request из conftest.py
        self.credentials = Credentials()
        self.driver = driver # Сохранение драйвера в экземпляре теста


    # Инициализация всех pages для использования в тестах:
        self.login_page = LoginPage(self.driver)
        self.products_page = ProductsPage(self.driver)
        self.cart_page = CartPage(self.driver)
        self.checkout_information = CheckoutYourInfoPage(self.driver)
        self.checkout_overview = CheckoutOverviewPage(self.driver)







