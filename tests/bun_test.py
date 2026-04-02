class TestBun:

    def test_get_name_return_correct_name(self, bun):
        assert bun.get_name() == "black bun", "название булки не совпадает"

    def test_get_price_return_correct_price(self, bun):
        assert bun.get_price() == 100, "цена булки не совпадает"