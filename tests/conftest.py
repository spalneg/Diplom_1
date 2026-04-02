import pytest
from bun import Bun
from ingredient import Ingredient

@pytest.fixture
def bun():
    return Bun("Краторная булка N-200i", 1255.0)

@pytest.fixture
def ingredient():
    return Ingredient("Биокотлета из марсианской Магнолии", "Начинки", 424)