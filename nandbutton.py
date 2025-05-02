import pygame
from LogicButton import LogicButton

class NandButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_NAND.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "nand"

    def calcOut(self, input1, input2):
        output = 0

        if not (input1 == 1 and input2 == 1):
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output