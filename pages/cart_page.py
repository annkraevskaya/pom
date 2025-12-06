import allure # Для шагов в отчете Allure
from base.base_pages import BasePage # Импорт базового класса страницы
from data.urls import Urls
class CartPage(BasePage): # Наследуем от BasePage

    _PAGE_URL = Urls._CART_PAGE  # URL страницы корзины

    #  Локаторы элементов на странице:

    _CHECKOUT_BUTTON =  "//button[@class='btn btn_action btn_medium checkout_button ']"
    _CONTINUE_SHOPPING_BUTTON = "//button[@name='continue-shopping']"
    _REMOVE_BUTTON = "//button[text()='Remove']"

 # Методы взаимодействия с элементами:

    @allure.step("Нажать на кнопку 'Checkout'")  # Шаг в отчете
    def click_checkout_button(self): # Создаем метод
        self.driver.find_element(*self._CHECKOUT_BUTTON).click() # Находим и кликаем по элементу

    @allure.step("Нажать на кнопку 'Continue Shopping'")
    def click_continue_shopping_button(self):
        self.driver.find_element(*self._CONTINUE_SHOPPING_BUTTON).click()

    @allure.step("Нажать на кнопку 'Remove'")
    def click_remove_button(self):
        self.driver.find_element(*self._REMOVE_BUTTON)




