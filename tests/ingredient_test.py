class TestIngredient:

    def test_get_price_return_correct_price(self, ingredient):
        assert ingredient.get_price() == 100, "цена ингредиента не совпадает"
        
    def test_get_name_return_correct_name(self, ingredient):
        assert ingredient.get_name() == "hot sauce", "название ингредиента не совпадает"

    def test_get_type_return_correct_type(self, ingredient):
        assert ingredient.get_type() == "SAUCE", "тип ингредиента не совпадает"