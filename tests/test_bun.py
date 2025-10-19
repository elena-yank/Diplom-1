import allure
import pytest

from praktikum.bun import Bun


class TestBun:

    @allure.title("Проверка названия после его присвоения")
    def  test_get_name_name_is_correct(self):
        bun = Bun("Булкозавр", 1000)
        assert bun.get_name() == "Булкозавр"

    @allure.title("Проверка атрибута цены")
    def test_get_price_successful(self):
        bun = Bun("Булкозавр", 1000)
        assert bun.get_price() == 1000

    @allure.title("Проверка создания бесплатной булки")
    def test_get_price_free_bun(self):
        bun = Bun("Халявная", 0)
        assert bun.get_price() == 0

    @allure.title("Проверка неправильного типа стоимости")
    def test_get_price_wrong_type(self):
        bun = Bun("Булкозавр", "тысяча")
        assert not isinstance(bun.get_price(), float)

    @allure.title("Проверка атрибутов name И price")
    def test_name_and_price(self):
        bun = Bun("Булкозавр", 1000.0)
        assert bun.name == "Булкозавр" and bun.price == 1000
