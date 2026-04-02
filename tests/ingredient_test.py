class TestIngredient:

    def test_get_price_return_correct_price(self, ingredient);
        assert ingredient.get_price == 424, "цена ингредиента не совпадает"
        
    def test_get_name_return_correct_name(self, ingredient):
        assert ingredient.get_name == "Биокотлета из марсианской Магнолии", "название ингредиента не совпадает"

    def test_get_type_return_correct_type(self, ingredient):
        assert ingredient.get_type == "Начинки", "тип ингредиента не совпадает"