import pygame
from pygame.locals import *
import math
import random

pygame.init()
screenHeight = 800
screenWidth = 500
screen = pygame.display.set_mode((screenWidth, screenHeight))


pygame.display.set_caption("Jungle Attack")

BLUE = (0, 0, 128)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)


        

class Player():
    def __init__(self, health, MOVESPEED, x, y, width, height, image, damage):
        self.health = health
        self.MOVESPEED = MOVESPEED
        self.rectangle = pygame.Rect(x, y, width, height)
        self.imageLoad = pygame.image.load(image)
        self.image = pygame.transform.scale(self.imageLoad, (width, height))
        self.damage = damage
        self.moveLeft = False
        self.moveRight = False
        self.moveUp = False
        self.moveDown = False

    def rect(self):
        return self.rectangle

    def damageTake(self, damage):
        self.health -= damage
        if self.health <= 0:
            return True
        else:
            return False
        
    def damageGive(self):
        return self.damage
        


class Animal():
    def __init__(self, health, MOVESPEED, x, y, width, height, image, damage, win):
        self.health = health
        self.MOVESPEED = MOVESPEED
        self.rectangle = pygame.Rect(x, y, width, height)
        self.imageLoad = pygame.image.load(image)
        self.image = pygame.transform.scale(self.imageLoad, (width, height))
        self.damage = damage
        self.win = win

    def rect(self):
        return self.rectangle

    def movement(self, playerRect):
        distanceX = playerRect.x - self.rectangle.x
        distanceY = playerRect.y - self.rectangle.y
        distance = math.hypot(distanceX, distanceY) #hypotenuse to calculate the distance
        if distance != 0:
            distanceX = distanceX / distance
            distanceY = distanceY / distance
        #move to the player at current location
            self.rectangle.x += distanceX * self.MOVESPEED
            self.rectangle.y += distanceY * self.MOVESPEED

    def damageTake(self, damage):
        self.health -= damage
        if self.health <= 0:
            return True
        else:
            return False
        
    def damageGive(self):
        return self.damage
    
    def getWinner(self):
        return self.win





    
def main():

    font = pygame.font.SysFont("Times New Roman, Arial", 20)
    text = font.render("""YOU GOT THE PERK AND ESCAPED! -- YOU WIN!""", True, WHITE)
    text2 = font.render("""YOU KILLED THE WRONG ANIMAL! -- GAME OVER!""", True, WHITE)
    
    FPS = 160
    fpsClock = pygame.time.Clock()


    background = pygame.image.load("background.png")
    imageWin = pygame.image.load("2.gif")
    imageLose = pygame.image.load("2.gif")

    pygame.mixer.init()
    sound = pygame.mixer.music.load('sound.wav')
    pygame.mixer.music.play(-1)
    
    player1 = Player(17000, 1, 200, 710, 150, 150, "2.gif", 15)
    jaguar1 = Animal(7000, 0.3, 300, 550, 70, 70, "jaguar.png", 5, 0)
    cheetah1 = Animal(7000, 0.3, 600, 300, 70, 70, "cheetah.png", 5, 0)
    snake1 = Animal(7000, 0.3, 100, 500, 50, 50, "snake.png", 5, 0)

    randomWinner = random.randint(1, 3)
    lion1 = Animal(7000, 1, 50, 100, 50, 50, "lion.png", 5, 1)
    tiger1 = Animal(7000, 1, 390, 100, 50, 50, "tiger.png", 5, 2)
    wolf1 = Animal(7000, 1, 220, 100, 70, 70, "wolf.png", 5, 3)

        #array
    enemies = [jaguar1, cheetah1, snake1, lion1, tiger1, wolf1]

    run = True
    while run:
        screen.blit(background,(0, 0))
        screen.blit(player1.image, player1.rectangle)
        for enemy in enemies:
            screen.blit(enemy.image, enemy.rectangle)

            
            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                            run = False


                    if event.type == KEYDOWN:
                        if event.key == K_a:
                            player1.moveRight = False
                            player1.moveLeft = True
                        if event.key == K_d:
                            player1.moveLeft = False
                            player1.moveRight = True
                        if event.key == K_w:
                            player1.moveDown = False
                            player1.moveUp = True
                        if event.key == K_s:
                            player1.moveUp = False
                            player1.moveDown = True

                    if event.type == KEYUP:
                        if event.key == K_ESCAPE:
                            pygame.quit()
                            sys.exit()
                        if event.key == K_a:
                            player1.moveLeft = False
                        if event.key == K_d:
                            player1.moveRight = False
                        if event.key == K_w:
                            player1.moveUp = False
                        if event.key == K_s:
                            player1.moveDown = False

            if player1.moveDown and player1.rectangle.bottom < screenHeight:
                player1.rectangle.top += player1.MOVESPEED
            if player1.moveUp and player1.rectangle.top > 0:
                player1.rectangle.top -= player1.MOVESPEED
            if player1.moveLeft and player1.rectangle.left > 0:
                player1.rectangle.left -= player1.MOVESPEED
            if player1.moveRight and player1.rectangle.right < screenWidth:
                player1.rectangle.right += player1.MOVESPEED

            jaguar1.movement(player1.rect())
            cheetah1.movement(player1.rect())
            snake1.movement(player1.rect())

            for enemy in enemies:
                if enemy.rect().colliderect(player1.rect()):#Check if enemy collides with player
                    if enemy.damageTake(player1.damageGive()):#Enemy takes damage            
                        if enemy.getWinner() != 0:
                            if enemy.getWinner() == randomWinner:
                                background = screen.fill(GREEN)
                                screen.blit(text, (screenWidth/2 - text.get_rect().width/2, screenHeight/2 - 100))
                                screen.blit(imageWin,(150, 320))
                            else:
                                background = screen.fill(BLACK)
                                screen.blit(text2, (screenWidth/2 - text2.get_rect().width/2, screenHeight/2 - 100))
                                screen.blit(imageLose,(150, 320))
                        enemies.remove(enemy)#Removes enemy if dead
                    if player1.damageTake(enemy.damageGive()):#Player also takes damage
                        print("GAMER OVER YOU DIED")
        

            

                    
            pygame.display.update()
            fpsClock.tick(FPS)

            
    pygame.quit()

main()
