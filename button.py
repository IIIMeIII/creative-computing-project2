import pygame

class Button:
    """
    This class creates a button that is used to complete actions

    Attributes:
        image (file): the image that will act as the button
        rect (object): stores the rectangular coordinates of the image
        clicked (boolean): flag used to evaluate if the button has been pressed
    """
    def __init__(self, xPos, yPos, buttonID = None, buttonImage = None):
        """
        Button class constructor

        Params:
            xPos (int): x position of the button rect
            yPos (int): y position of the button rect
            image (file): image used for the graphics of the button
        """
        if buttonID == 0: 
            self.image = pygame.image.load('images/buttons/button_0.png')
        elif buttonID == 1:
            self.image = pygame.image.load('images/buttons/button_1.png')
        elif buttonID == None:
            self.image = buttonImage
            
        self.rect = pygame.Rect(xPos, yPos, self.image.get_width(), self.image.get_height())   # type: ignore
        self.clicked = False

    def draw(self, surface):
        """
        Function that displays the button on the window at the passed in 
        x and y coordinates

        Params:
            surface (window): initialised display window
        """
        surface.blit(self.image, (self.rect.x, self.rect.y))
    
    def pressed(self):
        """
        Function that gets the current mouse position and evaluates if it
        is currently inside the button rect. clicked is only set to True
        when the left mouse button is clicked to prevent collidepoint()
        from running more than once

        Returns:
            boolean: used to trigger certain events whe the button is pressed
        """
        action = False
        mousePos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mousePos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False;

        return action