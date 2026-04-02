class TestBun:

    def test_get_name_return_correct_name(self, bun):
        assert bun.get_name == "Краторная булка N-200i", "название булки не совпадает"

    def test_get_price_return_correct_price(self, bun):
        assert bun.get_price == 1255.0, "цена булки не совпадает"