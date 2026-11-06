import pytest

from grid_map import GridMap

def test_map_dimensions():
    grid = GridMap(5, 7)

    assert grid.width == 5
    assert grid.height == 7

def test_map_dimensions_read_only():
    grid = GridMap(5, 7)

    with pytest.raises(AttributeError):
        grid.width = 10
        grid.height = 10

def test_invalid_width_height():
   with pytest.raises(ValueError):
       GridMap(-5, 0)