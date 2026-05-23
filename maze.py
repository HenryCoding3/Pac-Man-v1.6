from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (55, 55))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

class Enemy(GameSprite):
    side = 'left'
    def update(self):
        if self.rect.x <= 20:
            self.side = 'right'
        if self.rect.x >= win_width - 85:
            self.side = 'left'

        if self.side == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed



walls = sprite.Group()

win_width = 700
win_height = 500

wall_matrix = [
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1],
]

for i in range(len(wall_matrix)):
    for j in range(len(wall_matrix[i])):
        if wall_matrix[i][j] == 1:
            block = GameSprite('brick.png', 50 * j, i * 50, 0)
            walls.add(block)

window = display.set_mode((win_width, win_height))
display.set_caption('Pac-Man v.16')
background = transform.scale(image.load('BG.jpg'), (win_width, win_height))

player = Player('player.png', 5, win_height - 80, 2)
monster = Enemy('enemy.png', win_width - 80, 230, 4)
treasure = GameSprite('treasure.jpg', win_width - 120, win_height - 400, 0)

game = True
finish = False
clock = time.Clock()
FPS = 60

mixer.init()
mixer.music.load('music.mp3')
mixer.music.play()
money = mixer.Sound('money.mp3')
kick = mixer.Sound('kick.mp3')

font.init()
f = font.Font(None, 70)
win = f.render('you win!', True, (225,215,0))
lose = f.render('you lose!', True, (180, 0, 0))

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.blit(background, (0, 0))
        walls.draw(window)
        player.update()
        player.reset()

        monster.update()
        monster.reset()

        treasure.reset()
        

        if sprite.collide_rect(player, monster) or sprite.spritecollide(player, walls, False):
            finish = True
            window.blit(lose, (200, 200))
            kick.play()

        if sprite.collide_rect(player, treasure):
            finish = True
            window.blit(win, (200, 200))
            money.play()

    display.update()
    clock.tick(FPS)