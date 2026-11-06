class GridMap:

    def __init__(self, width: int, height: int) -> None:
        if width < 0 or height < 0:
            raise ValueError("width and height must be positive")

        self._width = width
        self._height = height

    @property
    def width(self) -> int:
        return self._width
    @property
    def height(self) -> int:
        return self._height