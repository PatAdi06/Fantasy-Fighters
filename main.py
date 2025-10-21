#Libraries
import pygame
from fighters import champions

#Initialising Pygame
pygame.init()

#Screen
width = 1000
height = 750
pygame.display.set_caption("Fantasy Fighters")
screen = pygame.display.set_mode((width, height))

#Backgrounds
elf_background = pygame.image.load("assets/background/background1.png").convert_alpha()
s_elf_background = pygame.transform.scale(elf_background, (width, height))

#Spritesheets
kitsune_spritesheet = pygame.image.load("assets/kitsune/kitsune_spritesheet.png").convert_alpha()
YT_spritesheet = pygame.image.load("assets/YT/YT_Spritesheet.png").convert_alpha()

#How many images/parts their are in each animation
kitsune_animateparts = [6, 8, 10, 10, 10, 2, 10]
YT_animateparts = [6, 8, 15, 3, 6, 3, 6]

#Information on the Sprites:
kitsune_dimensions = 128  #352
YT_dimensions = 125  #275
kitsune_scaled = 1.3
YT_scaled = 1.3
kitsune_off = [50, 100]
YT_off = [60, 95]
kitsune_info = [kitsune_dimensions, kitsune_scaled, kitsune_off]
YT_info = [YT_dimensions, YT_scaled, YT_off]

#Defining the Players
player = champions(1, 200, 490, False, kitsune_info, kitsune_spritesheet, kitsune_animateparts)
player2 = champions(2, 700, 490, True, YT_info, YT_spritesheet, YT_animateparts)

#Limiting Framerate of the Game
clock = pygame.time.Clock()
FPS_Maximum = 60

#Countdown Game Data
time_counter = 3
update_time = pygame.time.get_ticks()

#Loading Font
font_countdown = pygame.font.Font("font/Boxy-Bold.ttf", 50)
font_victory = pygame.font.Font("font/Boxy-Bold.ttf", 80)

#Variables for ending the round
end_round = False

#Function that will be used to draw text on the screen
def text(text, font, colour, x, y):
  image = font.render(text, True, colour)
  screen.blit(image, (x, y))

def health_indicator(health_points, x, y):
  percentage = health_points / 200
  multiplied_health = percentage * 275
  pygame.draw.rect(screen, (255, 0, 0), (x, y, 275, 25))
  pygame.draw.rect(screen, (0, 255, 0), (x, y, multiplied_health, 25))

#Making the game run
playing = True
while playing == True:
  pygame.display.update()
  clock.tick(FPS_Maximum)

  #Putting the Background onto the screen
  screen.blit(s_elf_background, (0, 0))

  #Checking time of the timer
  if time_counter > 0:
    string_time_counter = str(time_counter)
    colour = (155, 150, 255) #Colour of the Cooldown
    text(string_time_counter, font_countdown, colour, 450, 100)
    check_time = pygame.time.get_ticks() - update_time
    if check_time >= 1000:
      time_counter = time_counter - 1
      update_time = pygame.time.get_ticks()
  else:
    player.movement(width, height, screen, player2)
    player2.movement(width, height, screen, player)

  #Displayng Fighter on the Screen
  player.draw(screen)
  player2.draw(screen)

  #Restarting the Game and Victory Screen
  if player.living == False or player2.living == False:
    player.victory_screen(player2, screen)
    player2.victory_screen(player, screen)
    key_input = pygame.key.get_pressed()

    #Checking if Escape key was pressed to Restart Game
    if key_input[pygame.K_ESCAPE]:
     time_counter = 4
     player.living = True
     player2.living = True
     player = champions(1, 200, 490, False, kitsune_info, kitsune_spritesheet, kitsune_animateparts)
     player2 = champions(2, 700, 490, True, YT_info, YT_spritesheet, YT_animateparts)


  player.update_animation()
  player2.update_animation()

  #Players Health
  health_indicator(player.health_points, 30, 20)
  health_indicator(player2.health_points, 705, 20)

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      playing = False
      pygame.quit()

pygame.quit()