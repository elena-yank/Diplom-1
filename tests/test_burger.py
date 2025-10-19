import pytest
import allure
from unittest.mock import Mock

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient

class TestsBurger:
    @allure.title("Проверка ингредиентов и булки: после инициализации атрибутов они не заданы")
    def test_init_burger(self):
        burger = Burger()
        assert burger.ingredients == [] and burger.bun is None

    @allure.title("Проверка присвоения значения булки")
    def test_set_buns_successful(self):
        burger = Burger()
        bun = Bun("Булкозавр",1000)
        burger.set_buns(bun)
        assert burger.bun == bun and burger.bun.name == "Булкозавр"

    @allure.title("Проверка успешной замены булки при повторном присвоении")
    def test_set_buns_replace_bun(self):
        burger = Burger()
        bun1 = Bun("Булкомен",1000)
        bun2 = Bun("Булкозавр",1001)
        burger.set_buns(bun1)
        burger.set_buns(bun2)
        assert burger.bun == bun2 and burger.bun.name == "Булкозавр"

    @allure.title("Проверка возможности удаления булки")
    def test_set_buns_none(self):
        burger = Burger()
        bun = Bun("Булкозавр", 1000)
        burger.set_buns(bun)
        burger.set_buns(None)
        assert burger.bun is None

    @allure.title("Проверка успешного добавления ингредиента")
    def test_add_ingredient_successful(self):
        burger = Burger()
        ingredient = Ingredient("FILLING", "Котлета", 550)
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1 and burger.ingredients[0] == ingredient

    @allure.title("Проверка того, что каждый новый ингредиент добавляется в конец списка")
    def test_add_ingredients_list_end_successful(self):
        burger = Burger()
        ingredient1 = Ingredient("FILLING","Котлета", 550)
        ingredient2 = Ingredient("FILLING","Сыр",300)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        assert len(burger.ingredients) == 2 and burger.ingredients == [ingredient1, ingredient2]

    @allure.title("Проверка строки вместо списка при добавлении ингредиента")
    def test_add_ingredient_wrong_type(self):
        burger = Burger()
        ingredient = Ingredient("FILLING", "Котлета", 550)
        burger.add_ingredient(ingredient)
        bad_data = "Какая-то строчка"
        burger.add_ingredient(bad_data)
        assert not all(isinstance(i, Ingredient) for i in burger.ingredients) and len(burger.ingredients) == 2

    @allure.title("Проверка успешного удаления единственного ингредиента")
    def test_remove_ingredient_single_successful(self):
        burger = Burger()
        ingredient = Ingredient("FILLING", "Котлета", 5500)
        burger.add_ingredient(ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    @allure.title("Проверка успешного удаления ингредиента по индексу ")
    def test_remove_ingredient_by_index(self):
        burger = Burger()
        ingredient1 = Ingredient("FILLING", "Котлета", 550)
        ingredient2 = Ingredient("FILLING", "Сыр", 300)
        ingredient3 = Ingredient("FILLING", "Помидор", 100)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)
        burger.remove_ingredient(2)
        assert len(burger.ingredients) == 2 and [i.name for i in burger.ingredients] == ["Котлета", "Сыр"]


    @allure.title("Проверка удаления несуществующего ингредиента")
    def test_remove_ingredient_no_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient("FILLING", "Котлета", 5500)
        ingredient2 = Ingredient("FILLING", "Сыр", 300)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)

        with pytest.raises(IndexError):
            burger.remove_ingredient(2)
        assert [i.name for i in burger.ingredients] == ["Котлета", "Сыр"]

    @allure.title("Проверка удаления ингредиента из пустого списка")
    def  test_remove_ingredient_empty_list(self):
        burger = Burger()

        with pytest.raises(IndexError):
            burger.remove_ingredient(0)
        assert burger.ingredients == []


    @allure.title("Проверка смены позиции ингредиента внутри списка")
    def test_move_ingredient_inside_list(self):
        burger = Burger()
        ingredient1 = Ingredient("FILLING", "Котлета", 550)
        ingredient2 = Ingredient("FILLING", "Сыр", 300)
        ingredient3 = Ingredient("FILLING", "Помидор", 100)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)
        burger.move_ingredient(0,2)
        assert (len(burger.ingredients) == 3
                and [i.name for i in burger.ingredients] == ['Сыр', 'Помидор', 'Котлета'])

    @allure.title("Проверка перемещения ингредиента на его же позицию в списке")
    def test_move_ingredient_same_place(self):
        burger = Burger()
        ingredient1 = Ingredient("FILLING", "Котлета", 550)
        ingredient2 = Ingredient("FILLING", "Сыр", 300)
        ingredient3 = Ingredient("FILLING", "Помидор", 100)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)

        original_list = burger.ingredients.copy()
        burger.move_ingredient(1,1)
        assert len(burger.ingredients) == 3 and burger.ingredients == original_list


    @allure.title("Проверка перемещения ингредиента вне списка")
    def test_move_ingredient_no_such_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient("FILLING", "Котлета", 550)
        ingredient2 = Ingredient("FILLING", "Сыр", 300)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)

        with pytest.raises(IndexError):
            burger.move_ingredient(2,0)

        assert [i.name for i in burger.ingredients] == ["Котлета", "Сыр"]

    @allure.title("Проверка вычисления цены бургера")
    def test_get_price(self):
        burger = Burger()
        bun_mock = Mock()
        bun_mock.get_price.return_value = 1000.0
        burger.bun = bun_mock

        ingredient1 = Mock()
        ingredient1.get_price.return_value = 550.0
        ingredient2 = Mock()
        ingredient2.get_price.return_value = 100.0
        burger.ingredients = [ingredient1, ingredient2]

        expected_price = 1000.0 * 2 + 550.0 + 100.0
        assert burger.get_price() == expected_price

    @allure.title("Проверка создания чека")
    def test_get_receipt(self):
        burger = Burger()
        bun_mock = Mock()
        bun_mock.get_name.return_value = "Булкозавр"
        burger.bun = bun_mock

        ingredient_mock = Mock()
        ingredient_mock.get_type.return_value = "Sauce"
        ingredient_mock.get_name.return_value = "Горчица"
        burger.ingredients = [ingredient_mock]

        burger.get_price = Mock(return_value=2500.5)

        expected = "(==== Булкозавр ====)\n= sauce Горчица =\n(==== Булкозавр ====)\n\nPrice: 2500.5"
        assert burger.get_receipt() == expected

    @allure.title("Проверка создания чека без ингредиентов")
    def test_get_receipt_no_ingredient(self):
        burger = Burger()
        bun_mock = Mock()
        bun_mock.get_name.return_value = "Булкозавр"
        burger.bun = bun_mock

        burger.ingredients = []

        burger.get_price = Mock(return_value=1000.0)

        expected = "(==== Булкозавр ====)\n(==== Булкозавр ====)\n\nPrice: 1000.0"
        assert burger.get_receipt() == expected