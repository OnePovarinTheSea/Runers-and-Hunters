from pygame import *
from eee import *
from random import randint

font.init()
mixer.init()

# создание окна размером 700 на 500
window = display.set_mode((WIN_W, WIN_H))
# создание таймера
clock = time.Clock()

# название окна
display.set_caption("УБИВАЛКИ:3")
cirbi = mixer.Sound('../FIGHT/src/muhahaha.mp3')
cirbi.set_volume(0.2)

# задать картинку фона такого же размера, как размер окна
background = WorkClass("src/belgorodskie_polia.png", 0, 0, WIN_W, WIN_H)
warriornom1 = Puu("src/sprite1.png", X1, Y1, SIZE, SIZE,)
warriornom2 = Puu("src/sprite2.png", X2, Y2, SIZE, SIZE)
back_phone = WorkClass("src/beloe_pole.png", 0, 0, WIN_W, WIN_H)
label_end = Card(250,200,250,75,)
label_end.set_txt('Смерть.')
press_for_res = Card(55,300,635,50,)
press_for_res.set_txt('Нажми f, иначе вы тут навсегда!',45)
cookies = WorkClass("src/cute-bits.png",randint(0, WIN_W - SIZE),randint(0, WIN_H//2 - SIZE),SIZE-5,SIZE-5)
# игровой цикл
game = True
finish_cleaner_fordishes = False
while game:
    if not finish_cleaner_fordishes:
        # отобразить картинку фона
        background.drawing(window)
        back_phone.drawing(window)
        warriornom1.drawing(window)
        warriornom2.drawing(window)
        cookies.drawing(window)

        last_x1 = warriornom1.rect.x
        last_y1 = warriornom1.rect.y
        last_x2 = warriornom2.rect.x
        last_y2 = warriornom2.rect.y

        warriornom1.update(K_UP,K_DOWN,K_RIGHT,K_LEFT)
        warriornom2.update()

        if sprite.collide_mask(warriornom1,back_phone):
            warriornom1.rect.x = last_x1
            warriornom1.rect.y = last_y1
        if sprite.collide_mask(warriornom2,back_phone):
            warriornom2.rect.x = last_x2
            warriornom2.rect.y = last_y2
        if sprite.collide_mask(warriornom1,warriornom2):
            label_end.set_txt('Смерть.')
            label_end.draw(window)
            press_for_res.draw(window)
            display.update()
            finish_cleaner_fordishes = True
        if sprite.collide_mask(cookies,warriornom1):
            warriornom1.score += 1
            cookies.rect.x = randint(0, WIN_W - SIZE)
            cookies.rect.y = randint(0, WIN_H//2 - SIZE)
            while sprite.collide_mask(cookies,back_phone):
                cookies.rect.x = randint(0,WIN_W-SIZE)
                cookies.rect.y = randint(0,WIN_H//2-SIZE)
        if sprite.collide_mask(cookies,warriornom2):
            warriornom2.score += 1
            cookies.rect.x = randint(0, WIN_W - SIZE)
            cookies.rect.y = randint(0, WIN_H//2 - SIZE)
            while sprite.collide_mask(cookies,back_phone):
                cookies.rect.x = randint(0,WIN_W-SIZE)
                cookies.rect.y = randint(0,WIN_H//2-SIZE)
        if warriornom2.score >= 2:
            label_end.set_txt('синий M&M фигня.',28)
            label_end.draw(window)
            press_for_res.draw(window)
            display.update()
            finish_cleaner_fordishes = True
    # слушать события и обрабатывать
    for e in event.get():
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                cirbi.play()
            if e.key == K_f:
                if finish_cleaner_fordishes :
                    warriornom1.score = 0
                    warriornom2.score = 0
                    warriornom1.rect.y = Y1
                    warriornom1.rect.x = X1
                    warriornom2.rect.y = Y2
                    warriornom2.rect.x = X2
                    finish_cleaner_fordishes = False

        # выйти, если нажат "крестик"
        if e.type == QUIT:
            game = False
    # обновить экран, чтобы отобрзить все изменения
    display.update()
    clock.tick(FPS)