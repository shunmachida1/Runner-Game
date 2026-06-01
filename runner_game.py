import pygame
from sys import exit
from random import randint, choice

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        player_walk1 = pygame.image.load('Python/Runner game/runner graphics/Player/player_walk_1.png').convert_alpha()
        player_walk2 = pygame.image.load('Python/Runner game/runner graphics/Player/player_walk_2.png').convert_alpha()
        self.player_jump = pygame.image.load('Python/Runner game/runner graphics/Player/jump.png').convert_alpha()

        self.player_walk = [player_walk1, player_walk2]
        self.player_index = 0
        self.jump_sound = pygame.mixer.Sound('Python/Runner game/runner audio/jump.mp3')
        self.jump_sound.set_volume(0.2)

        self.image = self.player_walk[self.player_index]
        self.rect = self.image.get_rect(midbottom = (80, 300))
        self.player_gravity = 0

    def player_input(self):
        keys = pygame.key.get_pressed()
        self.mouse_clicks = pygame.mouse.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 280:
            self.player_gravity = -20
            self.jump_sound.play()

    def apply_gravity(self):
        self.player_gravity += 1
        self.rect.y += self.player_gravity
        if self.rect.bottom > 300:
            self.rect.bottom = 300

    def player_animation(self):
        if self.rect.bottom < 300:
            self.image = self.player_jump
        else:
            self.player_index += 0.1
            if self.player_index >= len(self.player_walk):
                self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]

    def update(self):
        self.player_input()
        self.apply_gravity()
        self.player_animation()
        

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        if type == 'fly':
            self.fly_1 = pygame.image.load('Python/Runner game/runner graphics/Fly/fly1.png')
            self.fly_2 = pygame.image.load('Python/Runner game/runner graphics/Fly/fly2.png')
            self.frames = [self.fly_1, self.fly_2]
            self.y_pos = 210
        else:
            self.snail_1 = pygame.image.load('Python/Runner game/runner graphics/snail/snail1.png')
            self.snail_2 = pygame.image.load('Python/Runner game/runner graphics/snail/snail2.png')
            self.frames = [self.snail_1, self.snail_2]
            self.y_pos = 300
        
        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (randint(900, 1100), self.y_pos))
        
    def obstacle_animation(self):
        self.animation_index += 0.1
        if self.animation_index >= len(self.frames):
            self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]

    def destroy(self):
        if self.rect.x < -100:
            self.kill()

    def update(self):
        self.rect.x -= 6
        self.obstacle_animation()
        self.destroy()

    
def display_score():
    global score, end_time
    score = int(pygame.time.get_ticks()/1000) - end_time
    return score

def collisions():
    if pygame.sprite.spritecollide(player.sprite, obstacle_group, False):
        return False
    else:
        return True

    
pygame.init()
screen = pygame.display.set_mode((800, 400))
clock = pygame.time.Clock()
pygame.display.set_caption("Runner")


#Surfaces

ground_surface = pygame.image.load('Python/Runner game/runner graphics/ground.png').convert_alpha()
ground_rect = ground_surface.get_rect(topleft = (0, 300))

sky_surface = pygame.image.load('Python/Runner game/runner graphics/Sky.png').convert_alpha()
sky_rect = sky_surface.get_rect(topleft = (0, 0))

player_stand = pygame.image.load("Python/Runner game/runner graphics/Player/player_stand.png").convert_alpha()
player_stand_rect = player_stand.get_rect(midbottom = (400, 200))

#Font

font = pygame.font.Font("Python/Runner game/runner font/Pixeltype.ttf", 50)


#Groups

player = pygame.sprite.GroupSingle()
player.add(Player())

obstacle_group = pygame.sprite.Group()

#Game State

game_state = True

#Timer

obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1600)

#End

title = font.render("Runner", False, "white")
title_rect = title.get_rect(midbottom = (400, 75))

player_stand = pygame.image.load("Python/Runner game/runner graphics/Player/player_stand.png").convert_alpha()
player_stand = pygame.transform.rotozoom(player_stand, 0, 1.5)
player_stand_rect = player_stand.get_rect(midbottom = (400, 250))

end_time = 0
score = 0

#Music

music = pygame.mixer.Sound('Python/Runner game/runner audio/music.wav')
music.set_volume(1)

music.play()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if game_state:
            if event.type == obstacle_timer:
                obstacle_group.add(Obstacle(choice(['fly', 'snail', 'snail', 'snail'])))
                
        else:
            obstacle_group.empty()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_state = True
                end_time = int(pygame.time.get_ticks()/1000)

    if game_state:
        screen.blit(sky_surface, sky_rect)
        screen.blit(ground_surface, ground_rect)

        score = display_score()

        player.draw(screen)
        player.update()

        obstacle_group.draw(screen)
        obstacle_group.update()
        
        game_state = collisions()

        score_surf = font.render(f"Score: {score}", False, "Black")
        score_surf_rect = score_surf.get_rect(midbottom = (400, 75))
        screen.blit(score_surf, score_surf_rect)

        pygame.display.update()
        clock.tick(60)

    else:
        screen.fill((94, 129, 162))
        screen.blit(player_stand, player_stand_rect)
        
        if score == 0:
            screen.blit(title, title_rect)
        else:
            score_message = font.render(f"Your Score: {score}", False, "white")
            score_message_rect = score_message.get_rect(midbottom = (400, 350))
            screen.blit(title, title_rect)
            screen.blit(score_message, score_message_rect)
            pygame.display.update()
            clock.tick(60)