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
    