from pygame import *
from random import randint
window_0 = display.set_mode((700, 500))
display.set_caption('Шутер')
image_1 = transform.scale(image.load('galaxy.jpg'),(700, 500))
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
mixer.music.set_volume(0.05)

class GameObject(sprite.Sprite) :
    def __init__(self, picture, x , y , speed_object, a, b) :
        super().__init__()
        self.picture = picture
        self.x = x
        self.y = y
        self.speed_object = speed_object
        self.image = transform.scale(image.load(picture),(a, b))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
    def draw(self) :
        window_0.blit(self.image, (self.rect.x, self.rect.y))
class Player_Game(GameObject) :
    def update(self)  :
        keypressed = key.get_pressed()
        if keypressed [K_a] and self.rect.x > 0 :
            self.rect.x -= self.speed_object
        if keypressed [K_d] and self.rect.x < 600 :
            self.rect.x += self.speed_object
    def fire(self) :
        bullet_object = Bullet('bullet.png', self.rect.centerx, self.rect.y, 15, 15, 20)
        group_bullet.add(bullet_object)
x = 0
class Player_Game_1(GameObject) :
    def update(self) :
        global x
        self.rect.y += self.speed_object
        if self.rect.y > 500 :
            self.rect.y = -40
            self.rect.x = randint(10 , 650)
            x += 1
class Bullet(GameObject) :
    def update(self) :
        self.rect.y -= self.speed_object
        if self.rect.y < 0 :
            self.kill()


gameobjet = Player_Game('rocket.png', 130, 420 , 3, 50, 70)
game_object_2 = GameObject('bullet.png', 420, 50, 50, 10, 15)
sound_money = mixer.Sound('fire.ogg')
finish = False
run = True
clock = time.Clock()
font.init()
font_1 = font.SysFont(None, 70)
text_win =  font_1.render('YOU WIN!', True , (255, 179, 0))
text_lose = font_1.render('YOU LOSE! :(', True , (255, 0 , 0))
group_monsters = sprite.Group()
group_bullet = sprite.Group()
died_montsers = 0

for a in range(10) :
    gameobjet_1 = Player_Game_1('ufo.png', randint(10, 650), -40 , randint(1, 3), 50, 40) 
    group_monsters.add(gameobjet_1)
while run :
    if not finish :
        
        window_0.blit(image_1, (0, 0))
        gameobjet.draw()
        group_monsters.draw(window_0)
        game_object_2.draw()
        gameobjet.update()  
        group_monsters.update()
        group_bullet.draw(window_0)
        group_bullet.update()
        text = font.SysFont(None, 40).render('ПРОПУЩЕНО:' + str(x), True , (255, 179, 0))
        window_0.blit(text,(30, 40) )
        sprite_group_0 = sprite.groupcollide(group_monsters, group_bullet, True, True)
        for b in sprite_group_0  :
            gameobjet_1 = Player_Game_1('ufo.png', randint(10, 650), -40 , randint(1, 3), 50, 40) 
            group_monsters.add(gameobjet_1)
            died_montsers += 1
        monsters = font.SysFont(None, 40).render('СЧЁТ:' + str(died_montsers), True , (255, 179, 0)) 
        window_0.blit(monsters, (30, 70))
        if x > 10  :
            finish = True 
            window_0.blit(text_lose,(200, 200))
        if died_montsers > 50  :
            finish = True
            window_0.blit(text_win, (200, 200))
    for a in event.get() :
        if a.type == QUIT :
            run = False
        elif a.type == KEYDOWN :
            if a.key == K_SPACE :
                gameobjet.fire()
            
    display.update()
    clock.tick(60)

