import pygame
pygame.init()

SCREENWIDTH = 1500
SCREENHEIGHT = 800
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
pygame.display.set_caption("CCP2 test")

SPEED = 7
FRAMES = 60
CLOCK = pygame.time.Clock()

BUTTONXPOS = SCREENWIDTH/2
BUTTONYPOS = SCREENHEIGHT/2

FONT = pygame.font.Font(None, 20)

testNOTImg = pygame.image.load('images/test_NOT.png')
testNANDImg = pygame.image.load('images/test_NAND.png')
testNORImg = pygame.image.load('images/test_NOR.png')
testANDImg = pygame.image.load('images/test_AND.png')
testORImg = pygame.image.load('images/test_OR.png')

testButton1Img = pygame.image.load('images/test_button.png')
testButton2Img = pygame.image.load('images/test_button_2.png')

testNOT = pygame.transform.scale(testNOTImg, (100, 100))
testNAND = pygame.transform.scale(testNANDImg, (100, 100))
testNOR = pygame.transform.scale(testNORImg, (100, 100))
testAND = pygame.transform.scale(testANDImg, (100, 100))
testOR = pygame.transform.scale(testORImg, (100, 100))

testButton1 = pygame.transform.scale(testButton1Img, (100, 30))
testButton2 = pygame.transform.scale(testButton2Img, (100, 30))

# button class
class Button:
    def __init__(self, image, rect): # assign object properties
        self.image = image
        self.rect = rect

    def draw(self):
        SCREEN.blit(self.image, (self.rect.x, self.rect.y))

class NotButton:
    def __init__(self):
        image = pygame.image.load('images/test_NOT.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))

        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 350, 100, 100)

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def calcOut(self, input1):
        output = 0

        if input1 == 1:
            output = 0
        else:
            output = 1

        print("1: ", input1)
        print("output: ", output)

        return output

    def returnRect(self):
        return self.buttonRect
        
class Player:
    def __init__(self):
        image = pygame.image.load('images/test_player.png')
        playerGraphics = pygame.transform.scale(image, (80, 80))

        self.image = playerGraphics
        self.playerRect = pygame.Rect(0, 0, 80, 80)

    def movement(self):
        keys = pygame.key.get_pressed()
        # up
        if keys[pygame.K_w] and self.playerRect.y - SPEED > 0 :
            self.playerRect.y -= SPEED
        # left
        if keys[pygame.K_a] and self.playerRect.x - SPEED > 0:
            self.playerRect.x -= SPEED
        # down
        if keys[pygame.K_s] and self.playerRect.y + SPEED  + self.playerRect.height< SCREENHEIGHT:
            self.playerRect.y += SPEED
        # right
        if keys[pygame.K_d] and self.playerRect.x + SPEED + self.playerRect.width < SCREENWIDTH:
            self.playerRect.x += SPEED

    def draw(self):
        SCREEN.blit(self.image, (self.playerRect.x, self.playerRect.y))

    def returnRect(self):
        return self.playerRect

# main loop     
def main():
    running = True

    # rectangle positions
    NOTrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 200, 100, 100)
    NANDrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 50, 100, 100)
    NORrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS + 250, 100, 100)
    ANDrect = pygame.Rect(BUTTONXPOS + 500, BUTTONYPOS - 200, 100, 100)
    ORrect = pygame.Rect(BUTTONXPOS + 500, BUTTONYPOS + 150, 100, 100)

    button1Rect = pygame.Rect(550, 350, 100, 30)
    button2Rect = pygame.Rect(800, 350, 100, 30)

    player = Player()
    nottButton = NotButton()

    notButton = Button(testNOT, NOTrect)
    norButton = Button(testNOR, NORrect)
    nandButton = Button(testNAND, NANDrect)
    andButton = Button(testAND, ANDrect)
    orButton = Button(testOR, ORrect)

    while running:
        keyPressed = pygame.key.get_pressed()
        events = pygame.event.get()
        CLOCK.tick(FRAMES)

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # fill screen with colour
        SCREEN.fill((249, 153, 203))

        #draw buttons
        notButton.draw()
        nottButton.draw()

        nandButton.draw()
        norButton.draw()
        andButton.draw()
        orButton.draw()

        # test class player
        player.draw()
        player.movement()

        # collision test
        if player.returnRect().colliderect(nottButton.returnRect()):
            # test option screen
            testSurface = pygame.Surface((600, 300))
            testSurface.fill((255, 255, 255))

            # clicked = False
            # mousePos = pygame.mouse.get_pos()
            # if button1Rect.collidepoint(mousePos):
            #     if pygame.mouse.get_pressed()[0] == 1 and clicked == False:
            #         clicked = True
            #         print("yer")

            # if button2Rect.collidepoint(mousePos):
            #     if pygame.mouse.get_pressed()[0] == 1 and clicked == False:
            #         clicked = True
            #         print("yer")

            SCREEN.blit(testSurface, (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150))
            SCREEN.blit(testButton1, (button1Rect.x, button1Rect.y))
            SCREEN.blit(testButton2, (button2Rect.x, button2Rect.y))

            # print("collision: not")
            
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit();

# only occurs when file is run directly
if __name__ == "__main__":
    main();