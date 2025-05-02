import pygame
from LogicButton import LogicButton

class AndButton(LogicButton):
    """
    Child class of the LogicButton Class

    Attributes:
        image (file): image used for the graphics of the button
        id (string): id to help differenciate between each logic button
    """
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_AND.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "and"

    def calcOut(self, input1, input2):
        output = 0

        if input1 == 1 and input2 == 1:
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output