from pygame import *

class GameSprite(sprite.Sprite):
  def __init__(self, player_image, player_x, player_y, player_speed, weight, height):
    super().__init__()
    self.image = transform.scale(image.load(player_image), (weight, height))
    self.speed = player_speed
    self.rect = self.image.get_rect()
    self.rect.x = player_x
    self.rect.y = player_y

  def reset(self):
    window.blit(self.image, (self.rect.x, self.rect.y)

#window game scene
back = (247, 255, 224) #warna background
win_width = 600
win_height = 500
window = display.set_mode((win_width, win_height))
window.fill(back)

#flags for game state
game = True
finish = False
clock = time.Clock()
FPS = 60

#create ball and paddles
ball = GameSprite('tennis_ball.png', 200, 200, 4, 50, 50)
racket1 = GameSprite('racket.png', 30, 200, 4, 50, 150)
racket2 = GameSprite('racket.png', 520, 200, 4, 50, 150)

font.init()
font = font.Font(None, 35)
lose1 = font.render('PLAYER 1 LOSE!', True, (18, 59, 54))
lose2 = font.render('PLAYER 2 LOSE!', True, (18, 59, 54))

speed_x = 3
speed_y = 3

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
      window.fill(back)
      racket1.update_l()
      racket2.update_r()
      ball.rect.x += speed_x
      ball.rect.y += speed_y
      if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball): #JIKA BOLA KENA RACKET1 DAN RACKET2, BOLA X MEMANTUL
          speed_x *= -1
          speed_y *= 1
      if ball.rect.y > win_height-50 or ball.rect.y < 0: #JIKA BOLEH KE PALING ATAS DAN  BAWAH, BOLA Y MEMANTUL
          speed_y *= -1
      if ball.rect.x < 0: #JIKA BOLA KE PALING KIRI, RACKET1 KALAH
          finish = True
          window.blit(lose1, (200,200))
          game_over = True
      if ball.rect.x > win_width: #JIKA BOLA KE PALING KANAN, RACKET2 KALAH
          finish = True
          window.blit(lose2, (200,200))
          game_over = True

