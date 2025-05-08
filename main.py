import pygame
import random
from collections import deque
from button import Button
from player import Player
from andButton import AndButton
from nandButton import NandButton
from orButton import OrButton
from norButton import NorButton
from notButton import NotButton
from cellularAutomataGenerator import CellularAutomataGenerator as cag
pygame.init()
BASEWIDTH = 256
BASEHEIGHT = 133
TILESIZE = 6
SCREENWIDTH = BASEWIDTH * TILESIZE 
SCREENHEIGHT = BASEHEIGHT * TILESIZE  
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))

FONT = pygame.font.Font(None, 32)
BGCOLOUR = (255, 255, 255)
pygame.display.set_caption("CCP2 test")

FRAMES = 60
CLOCK = pygame.time.Clock()

cellularAutomaton = cag(BASEWIDTH, BASEHEIGHT, 60, 13)
noiseMap = cellularAutomaton.genNoiseArray()
cellularMap = cellularAutomaton.applyCellularAutomata(noiseMap)

def inputSurface(logicButton):
    button0 = Button(550, 350, 0)
    button1 = Button(750, 350, 1)
    # test option screen
    input0 = False
    input1 = False
    inputSurf = pygame.Surface((600, 300))
    inputSurf.fill((255, 255, 255))
    
    inputsLeft = FONT.render("you have " + str(logicButton.maxInput) + " input(s)", True, (0))
    
    SCREEN.blit(inputSurf, (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150))
    SCREEN.blit(inputsLeft, (SCREENWIDTH/2 - 150, SCREENHEIGHT/2 - 150))
    button0.draw(SCREEN)
    button1.draw(SCREEN)

    if button0.getAction():
        input0 = True
    elif button1.getAction():
        input1 = True

    return input0, input1

def isSafeSpawn(cellularArray, row, col):
    for dy in [-1, 0, 1]: 
        for dx in [-1, 0, 1]: 
            if dx == 0 and dy == 0:
                continue # skip center cell
            # calculate neighbour coordinates
            nx = col + dx
            ny = row + dy 
            # check if neighbour is in bounds
            if 0 <= ny < cellularArray.shape[0] and 0 <= nx < cellularArray.shape[1]:
                # if surrounding neighbours are walls, area is not a safe place to spawn
                # the player
                if cellularArray[ny, nx] == 1:
                    return False
    return True
     
def playerStartPositions(cellularArray):
    validPositions = []
    for row in range(cellularArray.shape[0]): # y: rows
        for col in range(cellularArray.shape[1]): # x: columns
            if cellularArray[row, col] == 0 and isSafeSpawn(cellularArray, row, col):
                validPositions.append((col, row))

    if not validPositions:
        print("naur valid spots")
    return validPositions

def findButtonPos(validSpots, numButtons):
    availableSpots = min(numButtons, len(validSpots))
    return random.sample(validSpots, availableSpots)

allButtonTypes = [NotButton, NorButton, NandButton, AndButton, OrButton]
allButtons = []

allPlayerPositions = playerStartPositions(cellularMap)
allButtonPositions = findButtonPos(allPlayerPositions, 5)
playerPos = random.choice(allPlayerPositions)
# print("Got player position:", playerPos)
print("button positions:", allButtonPositions)

for col, row in allButtonPositions:
    buttonType = random.choice(allButtonTypes)
    button = buttonType(col * TILESIZE, row * TILESIZE)
    allButtons.append(button)

# main loop     
def main():
    running = True
    
    player = Player(playerPos[0] * TILESIZE, playerPos[1] * TILESIZE)

    while running:
        events = pygame.event.get()
        CLOCK.tick(FRAMES)

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # fill screen with colour
        SCREEN.fill(BGCOLOUR)
        cellularAutomaton.drawGrid(SCREEN, cellularMap, TILESIZE)
        
        #draw buttons
        for buttons in allButtons:
            buttons.draw(SCREEN)
        # test class player
        player.draw(SCREEN)
        
        player.movement(SCREENWIDTH, SCREENHEIGHT, cellularAutomaton.tiles, cellularMap)

        # collision test
        for buttons in allButtons:
            if not (player.playerRect.colliderect(buttons.buttonRect)):
                buttons.numInputs = 0
                continue
            if buttons.numInputs != buttons.maxInput:
                input0, input1 = inputSurface(buttons)
                if input0:
                    buttons.numInputs += 1
                    player.input[buttons.numInputs - 1] = 0
                    print("input: ", player.input)
                elif input1:
                    buttons.numInputs += 1
                    player.input[buttons.numInputs - 1] = 1
                    print("input: ", player.input)
        
            if buttons.numInputs == buttons.maxInput:
                buttons.calcOut(player.input[0], player.input[1])
                buttons.numInputs = 0
               
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit()

# only occurs when file is run directly
if __name__ == "__main__":
    main()