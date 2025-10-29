import allure
import pytest

from praktikum.bun import Bun
from data import BunTestData


class TestBun:

    @allure.title("Проверка названия после его присвоения")
    def  test_get_name_name_is_correct(self):
        bun = Bun(BunTestData.NAME_BUN_KOZAVR, BunTestData.PRICE_NORMAL)
        assert bun.get_name() == BunTestData.NAME_BUN_KOZAVR

    @allure.title("Проверка атрибута цены")
    def test_get_price_successful(self):
        bun = Bun(BunTestData.NAME_BUN_KOZAVR, BunTestData.PRICE_NORMAL)
        assert bun.get_price() == BunTestData.PRICE_NORMAL

    @allure.title("Проверка создания бесплатной булки")
    def test_get_price_free_bun(self):
        bun = Bun(BunTestData.NAME_BUN_FREE, BunTestData.PRICE_FREE)
        assert bun.get_price() == BunTestData.PRICE_FREE

    @allure.title("Проверка неправильного типа стоимости")
    def test_get_price_wrong_type(self):
        bun = Bun(BunTestData.NAME_BUN_KOZAVR, BunTestData.PRICE_WRONG_TYPE)
        assert not isinstance(bun.get_price(), float)

    @allure.title("Проверка атрибутов name И price")
    def test_name_and_price(self):
        bun = Bun(BunTestData.NAME_BUN_KOZAVR, BunTestData.PRICE_FLOAT)
        assert bun.name == BunTestData.NAME_BUN_KOZAVR and bun.price == BunTestData.PRICE_FLOAT