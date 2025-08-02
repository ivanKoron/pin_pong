from pygame import *
class GameSprite(sprite.Sprite):
    def __init__(self,player_image,player_x,player_y,player_speed,wight,height):
        super.()__init__()
        self.image = transform.scale(image_loud(player_image),(wight,height))
        self.rect = self.image.get_ract()
        self.rect.x = player_x
        self.rect.y = player_y
        self.speed = player_speed
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y)) 

class Player (GameSprite):
    def updata_l(self):
        if keys[K_UP] and self.rect.y>5:
            self.rect.y -= self.speed 
        if keys[K_DOWN] and self.rect.x < win_height - 80:
            self.rect.y += self.speed 
    def updata_r(self):
        if keys[K_w] and self.rect.y>5:
            self.rect.y -= self.speed 
        if keys[K_s] and self.rect.x < win_height - 80:
            self.rect.y += self.speed 
back = (200,255,255)
win_wight = 600
win_height = 500
window = display.set_mod((wight,height))
window.fill(back)


game = True
finish = False
time.Clock()
FPS = 60

racket1 = Player("racket.png",30,200,4,50,150)
racket2 = Player("racket.png",520,200,4,50,150)
ball = GameSprite("ball.png",200,200,4,50,50)

font.init()
font = font.Font(None, 35)
lose1 = font.render("Player1 Lose",True,(180,0,0))
lose2 = font.render("Player2 Lose",True,(180,0,0))

speed_x = 3
speed_y = 3

while game:
    for e in event.get():
        if e.type = QUIT:
            game = False
    if finish!=True:
        window.fill(back)
        racket1.updata_l()
        racket2.updata_r()
        ball.ract_x += speed_x
        ball.ract_y += speed_y
        if sprite.collider_ract(racket1,ball) orsprite.collider_ract(racket2,ball):
            ball.ract_x *= -1
            ball.ract_y *= 1
        if ball.ract_x <win_height - 50 or ball.ract_y <0:
            ball.ract_y *= -1


