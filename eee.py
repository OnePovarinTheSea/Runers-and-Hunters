from pygame import *


BLACK = (0,0,0)
RED = (255,0,0)
YELLOW = (255,255,0)
WIN_W = 700
WIN_H = 500
FPS = 15
X1, Y1 = 50 , 350
X2, Y2 = 625 , 300
SIZE = 25

class WorkClass(sprite.Sprite):
    def __init__(self, img, x, y, w, h):
        super().__init__()
        self.image = transform.scale(
            image.load(img),
            (w, h)
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def drawing(self, widow):
        widow.blit(self.image,(self.rect.x, self.rect.y))

class Puu(WorkClass):
    def __init__(self, img, x, y, w, h, blitz=5):
        super().__init__(img, x, y, w, h)
        self.blitz = blitz
        self.score = 0
    def update(self, up=K_w, down=K_s, right=K_d, left=K_a):
        keys_pressed = key.get_pressed()
        if keys_pressed[up]:
            self.rect.y -= self.blitz
        if keys_pressed[down]:
            self.rect.y += self.blitz
        if keys_pressed[left]:
            self.rect.x -= self.blitz
            self.image = transform.flip(self.image, True, False)
        if keys_pressed[right]:
            self.rect.x += self.blitz
            self.image = transform.flip(self.image, True, False)

class Area:
    def __init__(self,x,y,w,h,color=RED):
        self.rect = Rect(x,y,w,h)
        self.color = color
    def set_color(self,color):
        self.color = color
    def draw(self,window):
        draw.rect(window,self.color,self.rect)\

class Card(Area):
    def __init__(self,x,y,w,h,color=YELLOW):
        super().__init__(x,y,w,h,color)
    def set_txt(self,txt,size=70,color=BLACK,my_font='Times New Roman'):
        title = font.SysFont(my_font,size)
        self.image = title.render(txt,True,color)
    def draw(self,window,shift_x=10,shift_y=5):
        super().draw(window)
        window.blit(self.image,(self.rect.x+shift_x,self.rect.y+shift_y))
