import pytest
from bun import Bun
from ingredient import Ingredient
from burger import Burger
import pytest
from unittest.mock import Mock

@pytest.fixture
def bun():
    return Bun("Краторная булка N-200i", 1255.0)

@pytest.fixture
def ingredient():
    return Ingredient("Биокотлета из марсианской Магнолии", "Начинки", 424)

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def mock_bun():
    return Mock()

@pytest.fixture
def mock_ingredient():
    return Mock()