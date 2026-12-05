from pygame import *
from random import randint

mixer.init()
font.init()

GREEN = (154, 205, 50)
# BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
LAVAND = (230, 230, 250)

# class GameSprite(sprite.Sprite):
#     def __init__(self, player_image, player_x, player_y, player_w, player_h, player_speed):
#         super().__init__()
#         self.image = transform.scale(image.load(player_image), (player_w, player_h))
#         self.speed = player_speed
#         self.rect = self.image.get_rect()
#         self.rect.x = player_x
#         self.rect.y = player_y
#     def reset(self):
#         window.blit(self.image, (self.rect.x, self.rect.y))

# class Player(GameSprite):
#     def update(self):
#         keys_pressed = key.get_pressed()
#         if keys_pressed[K_a] and self.rect.x > 7:
#             self.rect.x -= self.speed
#         if keys_pressed[K_d] and self.rect.x < 620:
#             self.rect.x += self.speed

#     def fire(self):
#         bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 640/40, 1280/40, -5)
#         bullets.add(bullet)

WIN_H = 500
WIN_W = 700


window = display.set_mode((WIN_W, WIN_H))
display.set_caption('Пинг-понг')
clock = time.Clock()
FPS = 60

# win = font.SysFont('Lucida console', 64).render('ПОБЕДКА', 1, GREEN)
# loser = font.SysFont('Lucida console', 64).render('Проиграл', 1, RED)

game = True
finish = False

while game:
    window.fill(LAVAND)
    if not finish:
        pass

    for e in event.get():
        if e.type == QUIT:
            game = False

    display.update()
    clock.tick(FPS)