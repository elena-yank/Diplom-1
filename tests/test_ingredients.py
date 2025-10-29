import allure

from praktikum.ingredient import Ingredient
from data import IngredientTestData

class TestIngredient:
    @allure.title("Проверка атрибутов ingredient_type, name и price")
    def test_init_ingredient_type_name_and_price(self):
        ingredient = Ingredient(IngredientTestData.TYPE_SAUCE, IngredientTestData.NAME_KETCHUP, IngredientTestData.PRICE_NORMAL)
        assert ingredient.type == IngredientTestData.TYPE_SAUCE and  ingredient.name == IngredientTestData.NAME_KETCHUP and ingredient.price == IngredientTestData.PRICE_NORMAL

    @allure.title("Проверка типа ингредиента")
    def test_init_ingredient_type(self):
        ingredient = Ingredient(IngredientTestData.TYPE_SAUCE, IngredientTestData.NAME_KETCHUP, IngredientTestData.PRICE_NORMAL)
        assert ingredient.get_type() == IngredientTestData.TYPE_SAUCE

    @allure.title("Проверка правильного названия ингредиента")
    def  test_get_name_ingredient_name(self):
        ingredient = Ingredient(IngredientTestData.TYPE_SAUCE, IngredientTestData.NAME_KETCHUP, IngredientTestData.PRICE_NORMAL)
        assert ingredient.get_name() == IngredientTestData.NAME_KETCHUP

    @allure.title("Проверка правильного создания цены")
    def test_get_price_ingredient_price(self):
        ingredient = Ingredient(IngredientTestData.TYPE_SAUCE, IngredientTestData.NAME_KETCHUP, IngredientTestData.PRICE_NORMAL)
        assert ingredient.get_price() == IngredientTestData.PRICE_NORMAL

    @allure.title("Проверка создания с бесплатной булочкой")
    def test_get_price_ingredient_free_bun(self):
        ingredient = Ingredient(IngredientTestData.TYPE_SAUCE, IngredientTestData.NAME_KETCHUP, IngredientTestData.PRICE_FREE)
        assert ingredient.get_price() == IngredientTestData.PRICE_FREE