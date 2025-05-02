import pygame
from LogicButton import LogicButton

class OrButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_OR.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "or"

    def calcOut(self, input1, input2):
        output = 0

        if input1 or input2:
            output = 1

        print("1: ", input1)
        print("2: ", input2)

        return output