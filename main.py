from pygame import *
from random import randint

mixer.init()
font.init()

GREEN = (154, 205, 50)
# BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
LAVAND = (230, 230, 250)

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_w, player_h, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (player_w, player_h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_l(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y >= 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y <= WIN_H-72:
            self.rect.y += self.speed
        
        
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_i] and self.rect.y >= 5:
            self.rect.y -= self.speed
        if keys[K_k] and self.rect.y <= WIN_H-72:
            self.rect.y += self.speed


WIN_H = 500
WIN_W = 700

d_x = 4
d_y = -4

player_l = Player('racket.png', 25, 0, 39/2, 136/2, 5)
player_r = Player('racket.png', 650, 0, 39/2, 136/2, 5)
ball = GameSprite('tenis_ball.png', 325, 250, 50, 50, 3 )

window = display.set_mode((WIN_W, WIN_H))
display.set_caption('Пинг-понг')
clock = time.Clock()
FPS = 60

win = font.Font(None, 64).render('ПОБЕДКА', 1, GREEN)
lose_left = font.Font(None, 64).render('Правый GG', 1, RED)
lose_right = font.Font(None, 64).render('Левый GG', 1, RED)

game = True
finish = False

while game:
    window.fill(LAVAND)
    if not finish:
        player_l.reset()
        player_l.update_l()
        player_r.reset()
        player_r.update_r()
        ball.reset()

        ball.rect.x += d_x
        ball.rect.y += d_y
        if ball.rect.y >= WIN_H-50:
            d_y *= -1
        if ball.rect.y <= 0:
            d_y *= -1
        if sprite.collide_rect(ball, player_r) or sprite.collide_rect(ball, player_l):
            d_x *= -1

        if ball.rect.x <= 0:
            window.blit(lose_left, (250, 250))

        if ball.rect.x >= 700:
            window.blit(lose_right, (250, 250))


    for e in event.get():
        if e.type == QUIT:
            game = False

    display.update()
    clock.tick(FPS)