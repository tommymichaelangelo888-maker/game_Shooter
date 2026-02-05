from pygame import *
from random import randint
from time import time as timer
# membuat jendela permainan:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('game shooter')
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))
#membuat text
font.init()
font1 = font.Font(None, 32)
font2 = font.Font(None, 70)
# membuat musik
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')
# template karakter
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))    
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y 
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
# template player
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 10,15,10)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed # membuat ufo bergerak
        global lose
        if self.rect.y > win_height: # untuk ufo bergerak kebawah, kita kasih batas
            self.rect.x = randint(80, win_width-80) # muncul secara acak
            self.rect.y = 0 # untuk monster menghilang
            lose += 1 # menghitung missed
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
# penghitung
lose = 0
score = 0
rocket = Player('rocket.png', 20, 420, 65, 65, 12)
monsters = sprite.Group() # group monster
ufos = sprite.Group()
bullets = sprite.Group()
for i in range(1, 6):
    monster = Enemy('asteroid.png', randint(80, win_width-80), -40, 65, 65, randint(1, 2))
    monsters.add(monster)

for i in range(1, 6):
    ufo = Enemy('ufo.png', randint(80, win_width-80), -40, 65, 65, randint(1, 2))
    ufos.add(ufo)

clock = time.Clock()
FPS = 60
num_fire = 0
rel_time = False
finish = False
run = True 
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire <= 5 and rel_time == False:
                    num_fire += 1
                    fire_sound.play()
                    rocket.fire()
                if num_fire > 5 and rel_time == False:
                    last_time = timer()
                    rel_time = True
    if not finish:
        window.blit(background,(0, 0))
        monsters.draw(window)
        monsters.update()
        if score >= 5:
            ufos.draw(window)
            ufos.update()
        rocket.reset()
        rocket.update()
        bullets.draw(window)
        bullets.update()
        text_lose = font1.render('MISSED:' + str(lose), 1, (255, 0, 0))
        window.blit(text_lose, (10, 20))
        if rel_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload = font1.render('wait, reload ....', 1, (220, 0, 0))
                window.blit(reload, (250, 450))
            else:
                num_fire = 0
                rel_time = False
        text_win = font1.render('SCORE:' + str(score), 1, (255, 0, 0))
        window.blit(text_win, (10, 40))
        collides = sprite.groupcollide(bullets, monsters, True, True)
        for c in collides:
            score += 1
            monster = Enemy('asteroid.png', randint(80, win_width-80), -40, 65, 65, randint(1, 2))
            monsters.add(monster)
        if lose >= 10 or sprite.spritecollide(rocket, monsters, False) or sprite.spritecollide(rocket, ufos, False):
            lose = font2.render('You Lose', 1, (220, 0, 0))
            window.blit(lose, (250, 250))
            finish = True
        if score >= 20:
            win = font2.render('You win', 1, (220, 0, 0))
            window.blit(win, (250, 250))
            finish = True

    display.update()
    clock.tick(FPS)