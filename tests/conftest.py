import pytest
from bun import Bun
from ingredient import Ingredient
from burger import Burger
from database import Database
import pytest
from unittest.mock import Mock

@pytest.fixture
def bun():
    return Bun("black bun", 100)

@pytest.fixture
def ingredient():
    return Ingredient("SAUCE", "hot sauce", 100)

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def database():
    return Database()

@pytest.fixture
def mock_bun():
    return Mock()

@pytest.fixture
def mock_ingredient():
    return Mock()