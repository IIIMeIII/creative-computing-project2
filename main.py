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

def draw_screen(playerRect, notrect, nandrect, norrect, andrect, orrect):
    SCREEN.fill((249, 153, 203))
    
    SCREEN.blit(testNOT, (notrect.x, notrect.y))
    SCREEN.blit(testNAND, (nandrect.x, nandrect.y))
    SCREEN.blit(testNOR, (norrect.x, norrect.y))
    SCREEN.blit(testAND, (andrect.x, andrect.y))
    SCREEN.blit(testOR, (orrect.x, orrect.y))
    
    SCREEN.blit(testPlayer, (playerRect.x, playerRect.y))

    pygame.display.update()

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
        
def main():
    clock = pygame.time.Clock()
    active = True

    playerRect = pygame.Rect(0, 0, 80, 80)
    NOTrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 350, 100, 100)
    NANDrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS - 50, 100, 100)
    NORrect = pygame.Rect(BUTTONXPOS - 200, BUTTONYPOS + 250, 100, 100)
    ANDrect = pygame.Rect(BUTTONXPOS + 500, BUTTONYPOS - 200, 100, 100)
    ORrect = pygame.Rect(BUTTONXPOS + 500, BUTTONYPOS + 150, 100, 100)

    while active:
        keyPressed = pygame.key.get_pressed()
        clock.tick(FRAMES)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                active = False

        movement(playerRect, keyPressed)
        draw_screen(playerRect, NOTrect, NANDrect, NORrect, ANDrect, ORrect)

    pygame.quit();

if __name__ == "__main__":
    main();