import pygame

SCREENWIDTH = 1500
SCREENHEIGHT = 800
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
pygame.display.set_caption("CCP2 test")

SPEED = 7
FRAMES = 60

BUTTONXPOS = SCREENWIDTH/2
BUTTONYPOS = SCREENHEIGHT/2

testPlayerImg = pygame.image.load('images/test_player.png')

testNOTImg = pygame.image.load('images/test_NOT.png')
testNANDImg = pygame.image.load('images/test_NAND.png')
testNORImg = pygame.image.load('images/test_NOR.png')
testANDImg = pygame.image.load('images/test_AND.png')
testORImg = pygame.image.load('images/test_OR.png')

testPlayer = pygame.transform.scale(testPlayerImg, (80, 80))
testNOT = pygame.transform.scale(testNOTImg, (100, 100))
testNAND = pygame.transform.scale(testNANDImg, (100, 100))
testNOR = pygame.transform.scale(testNORImg, (100, 100))
testAND = pygame.transform.scale(testANDImg, (100, 100))
testOR = pygame.transform.scale(testORImg, (100, 100))

# button class
class Button:
    def __init__(self, image, rect): # assign object properties
        self.image = image
        self.rect = rect

    def draw(self):
        SCREEN.blit(self.image, (self.rect.x, self.rect.y))

# player movement function
def movement(player, keys):
    # up
    if keys[pygame.K_w] and player.y - SPEED > 0 :
        player.y -= SPEED
    # left
    if keys[pygame.K_a] and player.x - SPEED > 0:
        player.x -= SPEED
    # down
    if keys[pygame.K_s] and player.y + SPEED  + player.height< SCREENHEIGHT:
        player.y += SPEED
    # right
    if keys[pygame.K_d] and player.x + SPEED + player.width < SCREENWIDTH:
        player.x += SPEED

# main loop     
def main():
    clock = pygame.time.Clock()
    active = True

    # rectangle positions
    playerRect = pygame.Rect(0, 0, 80, 80)
    NOTrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 350, 100, 100)
    NANDrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 50, 100, 100)
    NORrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS + 250, 100, 100)
    ANDrect = pygame.Rect(BUTTONXPOS + 500, BUTTONYPOS - 200, 100, 100)
    ORrect = pygame.Rect(BUTTONXPOS + 500, BUTTONYPOS + 150, 100, 100)

    notButton = Button(testNOT, NOTrect)
    norButton = Button(testNOR, NORrect)
    nandButton = Button(testNAND, NANDrect)
    andButton = Button(testAND, ANDrect)
    orButton = Button(testOR, ORrect)

    while active:
        keyPressed = pygame.key.get_pressed()
        clock.tick(FRAMES)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                active = False

        # player movement
        movement(playerRect, keyPressed)

        # fill screen with colour
        SCREEN.fill((249, 153, 203))

        #draw buttons
        notButton.draw()
        nandButton.draw()
        norButton.draw()
        andButton.draw()
        orButton.draw()

        # draw player
        SCREEN.blit(testPlayer, (playerRect.x, playerRect.y))

        # collision test
        if playerRect.colliderect(NOTrect):
            print("collision: not")
            
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit();

# only occurs when file is run directly
if __name__ == "__main__":
    main();