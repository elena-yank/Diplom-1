import allure

from praktikum.ingredient import Ingredient

class TestIngredient:
    @allure.title("Проверка атрибутов ingredient_type, name и price")
    def test_init_ingredient_type_name_and_price(self):
        ingredient = Ingredient("Соус","Кетчунез", 100)
        assert ingredient.type =="Соус" and  ingredient.name == "Кетчунез" and ingredient.price == 100

    @allure.title("Проверка типа ингредиента")
    def test_init_ingredient_type(self):
        ingredient = Ingredient("Соус", "Кетчунез", 100)
        assert ingredient.get_type() == "Соус"

    @allure.title("Проверка правильного названия ингредиента")
    def  test_get_name_ingredient_name(self):
        ingredient = Ingredient("Соус","Кетчунез", 100)
        assert ingredient.get_name() == "Кетчунез"

    @allure.title("Проверка правильного создания цены")
    def test_get_price_ingredient_price(self):
        ingredient = Ingredient("Соус","Кетчунез", 100)
        assert ingredient.get_price() == 100

    @allure.title("Проверка создания с бесплатной булочкой")
    def test_get_price_ingredient_free_bun(self):
        ingredient = Ingredient("Соус","Кетчунез", 0)
        assert ingredient.get_price() == 0