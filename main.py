import pygame
import button
import andbutton
import orbutton
import notbutton
import nandbutton
import norbutton
pygame.init()

SCREENWIDTH = 1500
SCREENHEIGHT = 800
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
FONT = pygame.font.Font(None, 32)
pygame.display.set_caption("CCP2 test")

SPEED = 7
FRAMES = 60
CLOCK = pygame.time.Clock()

testButton1Img = pygame.image.load('images/test_button.png')
testButton2Img = pygame.image.load('images/test_button_2.png')

testButton1 = pygame.transform.scale(testButton1Img, (100, 30))
testButton2 = pygame.transform.scale(testButton2Img, (100, 30))

    
class Player:
    def __init__(self):
        image = pygame.image.load('images/test_player.png')
        playerGraphics = pygame.transform.scale(image, (80, 80))

        self.image = playerGraphics
        self.playerRect = pygame.Rect(0, 0, 80, 80)
        self.input = [None, None]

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

def inputSurface(button):
    # test option screen
    testSurface = pygame.Surface((600, 300))
    testSurface.fill((255, 255, 255))

    if button.id == "and" or button.id == "or" or button.id == "nand" or button.id == "nor":
        textSurf = FONT.render("you have to choose 2 inputs", True, (0))
    else:
        textSurf = FONT.render("you have to choose 1 input", True, (0))
    
    SCREEN.blit(testSurface, (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150))
    SCREEN.blit(textSurf, (SCREENWIDTH/2 - 150, SCREENHEIGHT/2 - 150))

# map test
def initMap():
    pass
# main loop     
def main():
    running = True
    

    player = Player()
    yer = button.Button(550, 350, testButton1)
    ner = button.Button(750, 350, testButton2)

    notButton = notbutton.NotButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 350)
    norButton = norbutton.NorButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 + 250)
    nandButton = nandbutton.NandButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 50)
    andButton = andbutton.AndButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 - 200)
    orButton = orbutton.OrButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 + 150)

    tempList = [notButton, norButton, nandButton, andButton, orButton]

    while running:
        events = pygame.event.get()
        CLOCK.tick(FRAMES)

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # fill screen with colour
        SCREEN.fill((249, 153, 203))

        #draw buttons
        for buttons in tempList:
            buttons.draw(SCREEN)

        # test class player
        player.draw()
        player.movement()

        # collision test
        for buttons in tempList:
            if not (player.playerRect.colliderect(buttons.buttonRect)):
                buttons.numInputs = 0
                continue

            if buttons.numInputs != buttons.maxInput:
                inputSurface(buttons)
                yer.draw(SCREEN)
                ner.draw(SCREEN)

                if yer.getAction():
                    buttons.numInputs += 1
                    player.input[buttons.numInputs - 1] = 0
                    print("input: ", player.input)
                if ner.getAction():
                    buttons.numInputs += 1
                    player.input[buttons.numInputs - 1] = 1
                    print("input: ", player.input)
        
            if buttons.numInputs == buttons.maxInput:
                buttons.calcOut(player.input[0], player.input[1])
                buttons.numInputs = 0
                
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit();

# only occurs when file is run directly
if __name__ == "__main__":
    main();