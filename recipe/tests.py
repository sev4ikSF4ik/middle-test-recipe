from django.test import TestCase
from .models import Category, Recipe

class RecipeAppTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Десерти")
        self.recipe = Recipe.objects.create(
            title="Торт",
            description="Смачний торт",
            instructions="Пекти 40 хвилин",
            ingredients="Борошно, яйця, цукор",
            category=self.category
        )

    def test_category_creation_and_iter(self):
        self.assertIn("Десерти", list(self.category))

    def test_recipe_creation(self):
        self.assertEqual(self.recipe.title, "Торт")
        self.assertEqual(self.recipe.category.name, "Десерти")