import pytest
from recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe

def test_ingredient_init():
    ing = Ingredient("Мука", 500.0, "г")
    assert ing.name == "Мука"
    assert ing.quantity == 500.0
    assert ing.unit == "г"


def test_ingredient_str():
    ing = Ingredient("Мука", 500.0, "г")
    assert str(ing) == "Мука: 500.0 г"


def test_ingredient_eq_same_name_and_unit():
    a = Ingredient("Мука", 100, "г")
    b = Ingredient("Мука", 500, "г")
    assert a == b


def test_ingredient_eq_different_name():
    a = Ingredient("Мука", 100, "г")
    b = Ingredient("Сахар", 100, "г")
    assert a != b


def test_ingredient_eq_different_unit():
    a = Ingredient("Мука", 100, "г")
    b = Ingredient("Мука", 100, "кг")
    assert a != b

def test_recipe_init():
    ing = Ingredient("Мука", 500, "г")
    r = Recipe("Пицца", [ing])
    assert r.title == "Пицца"
    assert r.ingredients == [ing]


def test_recipe_add_new_ingredient():
    r = Recipe("Пицца", [])
    r.add_ingredient(Ingredient("Мука", 500, "г"))
    assert len(r.ingredients) == 1
    assert r.ingredients[0].quantity == 500.0


def test_recipe_add_existing_ingredient_sums_quantity():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r.add_ingredient(Ingredient("Мука", 200, "г"))
    assert len(r.ingredients) == 1
    assert r.ingredients[0].quantity == 700.0


def test_recipe_scale_returns_new_object():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = r.scale(2)
    assert r2 is not r
    assert r.ingredients[0].quantity == 500.0


def test_recipe_scale_multiplies_quantities():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = r.scale(2)
    assert r2.ingredients[0].quantity == 1000.0


@pytest.mark.parametrize("ratio", [0, -1, -0.5])
def test_recipe_scale_invalid_ratio_raises(ratio):
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    with pytest.raises(ValueError):
        r.scale(ratio)


def test_recipe_len_returns_unique_count():
    r = Recipe("Пицца", [
        Ingredient("Мука", 500, "г"),
        Ingredient("Соль", 10, "г"),
    ])
    assert len(r) == 2

def test_shopping_list_add_recipe():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    sl = ShoppingList()
    sl.add_recipe(r, 2)
    items = sl.get_list()
    assert len(items) == 1
    assert items[0].quantity == 1000.0


@pytest.mark.parametrize("portions", [0, -1])
def test_shopping_list_invalid_portions_raises(portions):
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    sl = ShoppingList()
    with pytest.raises(ValueError):
        sl.add_recipe(r, portions)


def test_shopping_list_remove_recipe():
    r1 = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = Recipe("Хлеб", [Ingredient("Соль", 10, "г")])
    sl = ShoppingList()
    sl.add_recipe(r1, 1)
    sl.add_recipe(r2, 1)
    sl.remove_recipe("Пицца")
    items = sl.get_list()
    assert len(items) == 1
    assert items[0].name == "Соль"


def test_shopping_list_remove_missing_recipe_no_error():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    sl = ShoppingList()
    sl.add_recipe(r, 1)
    sl.remove_recipe("Незнакомое блюдо")
    assert len(sl.get_list()) == 1


def test_shopping_list_get_list_sums_same_ingredients():
    r1 = Recipe("Маргарита", [Ingredient("Мука", 300, "г")])
    r2 = Recipe("4 сыра", [Ingredient("Мука", 300, "г")])
    sl = ShoppingList()
    sl.add_recipe(r1, 1)
    sl.add_recipe(r2, 1)
    items = sl.get_list()
    assert len(items) == 1
    assert items[0].quantity == 600.0


def test_shopping_list_get_list_sorted_by_name():
    r = Recipe("Пицца", [
        Ingredient("Сыр", 200, "г"),
        Ingredient("Мука", 500, "г"),
        Ingredient("Базилик", 5, "г"),
    ])
    sl = ShoppingList()
    sl.add_recipe(r, 1)
    items = sl.get_list()
    names = []
    for i in items:
        names.append(i.name)
    assert names == sorted(names)


def test_shopping_list_add_combines():
    r1 = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = Recipe("Хлеб", [Ingredient("Соль", 10, "г")])
    sl1 = ShoppingList()
    sl1.add_recipe(r1, 1)
    sl2 = ShoppingList()
    sl2.add_recipe(r2, 1)
    combined = sl1 + sl2
    assert len(combined.get_list()) == 2


def test_shopping_list_add_does_not_modify_originals():
    r1 = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = Recipe("Хлеб", [Ingredient("Соль", 10, "г")])
    sl1 = ShoppingList()
    sl1.add_recipe(r1, 1)
    sl2 = ShoppingList()
    sl2.add_recipe(r2, 1)
    _ = sl1 + sl2
    assert len(sl1.get_list()) == 1
    assert len(sl2.get_list()) == 1