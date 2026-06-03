# Система управления рецептами

Учебный проект на Python: библиотека для управления кулинарными рецептами.
Позволяет описывать блюда и их ингредиенты, масштабировать рецепты на
нужное число порций и автоматически собирать список покупок сразу для
нескольких рецептов, объединяя одинаковые продукты.

## Установка


```bash
git clone https://github.com/matyxabruho/tp_hw2.git
cd tp_hw2
pip install -r requirements.txt
```

## Пример использования в коде


```python
from recipes import Ingredient, Recipe, ShoppingList

margarita = Recipe("Пицца Маргарита", [
    Ingredient("Мука", 300, "г"),
    Ingredient("Сыр", 200, "г"),
    Ingredient("Томаты", 150, "г"),
])

shopping = ShoppingList()
shopping.add_recipe(margarita, portions=2)

for item in shopping.get_list():
    print(item)
```

Запуск тестов из корня проекта:

```bash
pytest
```

## Автор

Дронов Матвей Дмитриевич, группа ББИ2506.