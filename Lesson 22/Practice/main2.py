class Square:
    """
    Attributes:
        width (float):
    Methods:
        __init__(width):
        get_area():
    """

    def __init__(self, width: float):
        """
        Parameters:
            width (float):
        """
        self.width = width

    def get_area(self) -> float:
        """
        Returns:
             float:
        """
        return self.width ** 2