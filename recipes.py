class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str) -> None:
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self) -> float:
        return self._quantity

    @quantity.setter
    def quantity(self, value: float) -> None:
        value = float(value)
        if value <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = value

    def __str__(self) -> str:
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self) -> str:
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Ingredient):
            return NotImplemented
        return self.name == other.name and self.unit == other.unit
class Recipe:
    def __init__(self, title: str, ingredients: list = None) -> None:
        self.title = title
        if ingredients is None:
            self.ingredients = []
        else:
            self.ingredients = list(ingredients)

    def add_ingredient(self, ingredient: Ingredient) -> None:
        for existing in self.ingredients:
            if existing == ingredient:
                existing.quantity = existing.quantity + ingredient.quantity
                return
        self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio) -> bool:
        return isinstance(ratio, (int, float)) and ratio > 0

    def scale(self, ratio: float) -> "Recipe":
        if not Recipe.is_valid_ratio(ratio):
            raise ValueError("Коэффициент должен быть положительным числом")
        scaled = []
        for ing in self.ingredients:
            scaled.append(Ingredient(ing.name, ing.quantity * ratio, ing.unit))
        return Recipe(self.title, scaled)

    def __len__(self) -> int:
        return len(self.ingredients)

    def __str__(self) -> str:
        if not self.ingredients:
            return self.title
        lines = [self.title]
        for ing in self.ingredients:
            lines.append(f"  - {ing}")
        return "\n".join(lines)
class ShoppingList:
    def __init__(self) -> None:
        self._items = []

    def add_recipe(self, recipe: Recipe, portions: float) -> None:
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")
        scaled = recipe.scale(portions)
        for ing in scaled.ingredients:
            self._items.append((ing, recipe.title))

    def remove_recipe(self, title: str) -> None:
        remaining = []
        for item in self._items:
            if item[1] != title:
                remaining.append(item)
        self._items = remaining

    def get_list(self) -> list:
        totals = {}
        for ingredient, _ in self._items:
            key = (ingredient.name, ingredient.unit)
            if key in totals:
                totals[key] = totals[key] + ingredient.quantity
            else:
                totals[key] = ingredient.quantity

        result = []
        for (name, unit), quantity in totals.items():
            result.append(Ingredient(name, quantity, unit))

        def by_name(ing: Ingredient) -> str:
            return ing.name

        result.sort(key=by_name)
        return result

    def __add__(self, other: "ShoppingList") -> "ShoppingList":
        combined = ShoppingList()
        combined._items = self._items + other._items
        return combined
class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients: list = None) -> None:
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio: float) -> "DietaryRecipe":
        base = super().scale(ratio)
        return DietaryRecipe(self.title, self.diet_type, base.ingredients)

    def __str__(self) -> str:
        return f"[{self.diet_type}] {super().__str__()}"