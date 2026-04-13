from unittest.mock import Mock
import pytest


class TestBurger:
    
    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients

    def test_remove_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert mock_ingredient not in burger.ingredients

    def test_move_ingredient(self, burger):
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[1] == mock_ingredient_1

    @pytest.mark.parametrize("bun_price, ingredient_price, expected", 
    [(300, [200], 800),        
    (200, [100, 300], 800),  
    (100, [], 200),])
    def test_get_price(self, burger, bun_price, ingredient_price, expected):
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)

        for price in ingredient_price:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = price
            burger.add_ingredient(mock_ingredient)

        assert burger.get_price() == expected

    def test_get_receipt(self, burger, mock_bun, mock_ingredient):
        mock_bun.get_name.return_value = "white bun"
        mock_bun.get_price.return_value = 200
        mock_ingredient.get_type.return_value = "FILLING"
        mock_ingredient.get_name.return_value = "dinosaur"
        mock_ingredient.get_price.return_value = 200
        expected_price = str(200 * 2 + 200)
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        receipt = burger.get_receipt()
        expected_receipt = (
        "(==== white bun ====)\n"
        "= filling dinosaur =\n"
        "(==== white bun ====)\n\n"
        f"Price: {expected_price}"
    )
        assert receipt == expected_receipt
