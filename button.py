import pygame

class Button:
    """
    This class creates a button that is used to complete actions

    Attributes:
        image (file): the image that will act as the button
        rect (object): stores the rectangular coordinates of the image
        clicked (boolean): flag used to evaluate if the button has been pressed
    """
    def __init__(self, x_pos, y_pos, buttonID):
        """
        Button class constructor

        Params:
            x_pos (int): x position of the button rect
            y_pos (int): y position of the button rect
            image (file): image used for the graphics of the button
        """
        if buttonID == 0: 
            self.image = pygame.image.load('images/test_button.png')
        elif buttonID == 1:
            self.image = pygame.image.load('images/test_button_2.png')
        
        self.image = pygame.transform.scale(self.image, (100, 30))
        self.rect = self.image.get_rect()  
        self.rect.topleft = (x_pos, y_pos)
        self.clicked = False

    def draw(self, surface):
        """
        Function that displays the button on the window at the passed in 
        x and y coordinates

        Params:
            surface (window): initialised display window
        """
        surface.blit(self.image, (self.rect.x, self.rect.y))
    
    def getAction(self):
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