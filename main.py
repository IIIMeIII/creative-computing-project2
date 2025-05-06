import pygame
from Button import Button
from Player import Player
from AndButton import AndButton
from NandButton import NandButton
from OrButton import OrButton
from NorButton import NorButton
from NotButton import NotButton
import random
from CellularAutomataGenerator import CellularAutomataGenerator as cag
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

cellularAutomaton = cag(BASEWIDTH, BASEHEIGHT, 60, 10)
noiseMap = cellularAutomaton.genNoiseArray()
cellularMap = cellularAutomaton.applyCellularAutomata(noiseMap)

def inputSurface(logicButton, button0, button1):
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

def isSafe(cellularArray, row, col):
     for dy in [-1, 0, 1]: 
        for dx in [-1, 0, 1]: 
            # calculate neighbour coordinates
            nx = col + dx
            ny = row + dy 
            if 0 <= ny < cellularArray.shape[0] and 0 <= nx < cellularArray.shape[1]:
                if cellularArray[ny, nx] == 1:
                    return False
        return True
     
def findPlayerStartPos(cellularArray):
    validPositions = []
    for row in range(cellularArray.shape[1]): # y: rows
        for col in range(cellularArray.shape[0]): # x: columns
            if cellularArray[col, row] == 0:
                validPositions.append((col, row))

    if not validPositions:
        print("naur valid spots")
    return random.choice(validPositions)

playerPos = findPlayerStartPos(cellularMap)
print("player start pos:", playerPos)

# main loop     
def main():
    running = True
    
    player = Player(playerPos[0] * TILESIZE, playerPos[1] * TILESIZE)
    yer = Button(550, 350, 0)
    ner = Button(750, 350, 1)

    # canMove = canPlayerMove(cellularMap)

    notButton = NotButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 350)
    norButton = NorButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 + 250)
    nandButton = NandButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 50)
    andButton = AndButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 - 200)
    orButton = OrButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 + 150)

    tempList = [notButton, norButton, nandButton, andButton, orButton]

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
        for buttons in tempList:
            buttons.draw(SCREEN)
        # test class player
        player.draw(SCREEN)
        
        player.movement(SCREENWIDTH, SCREENHEIGHT, cellularAutomaton.tiles, cellularMap)

        # collision test
        for buttons in tempList:
            if not (player.playerRect.colliderect(buttons.buttonRect)):
                buttons.numInputs = 0
                continue

            if buttons.numInputs != buttons.maxInput:
                input0, input1 = inputSurface(buttons, yer, ner)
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