import pygame

class Player:
    def __init__(self, xPos, yPos):
        image = pygame.image.load('images/test_player.png')
        playerGraphics = pygame.transform.scale(image, (50, 50))

# new_x = self.x + dx
#         new_y = self.y + dy
#         if self.map.is_walkable(new_x, new_y):
#             self.x = new_x
#             self.y = new_y
        self.image = playerGraphics
        self.xPos = xPos
        self.yPos = yPos
        self.playerRect = pygame.Rect(self.xPos, self.yPos, playerGraphics.get_width() / 10, playerGraphics.get_height() / 10)
        self.input = [None, None]
        self.speed = 10

    def movement(self, maxWidth, maxHeight):
        keys = pygame.key.get_pressed()
        # up
        if keys[pygame.K_w] and self.playerRect.y - self.speed > 0 :
            self.playerRect.y -= self.speed
        # left
        if keys[pygame.K_a] and self.playerRect.x - self.speed > 0:
            self.playerRect.x -= self.speed
        # down
        if keys[pygame.K_s] and self.playerRect.y + self.speed  + self.image.get_height() < maxWidth:
            self.playerRect.y += self.speed
        # right
        if keys[pygame.K_d] and self.playerRect.x + self.speed + self.image.get_width() < maxHeight:
            self.playerRect.x += self.speed

    def draw(self, screen):
        screen.blit(self.image, (self.playerRect.x, self.playerRect.y))