import pygame

class champions():
    def __init__ (player, number_control, x, y, turning, info, spritesheet, animateparts):
        player.sprite = pygame.image.load("assets/testsprite.png").convert_alpha()
        player.rect = player.sprite.get_rect()
        player.attack = 0
        player.attack_state = False
        player.health_points = 200
        player.turning = turning
        player.number_controller = number_control #Helps decide what player uses certain keys

        player.dimensions = info[0]
        player.scale = info[1]
        player.off = info[2]
        player.animation_list = player.image_loading(spritesheet, animateparts)
        player.action_type = 0 
        player.frame_part = 0
        player.animate_image = player.animation_list[player.action_type][player.frame_part]

        #Idle = 0 (Initially), Index in the Array (action_type)
        player.moving = False #1st Index
        player.jumping = False #2nd Index
        player.attack1 = False #3rd Index
        player.attack2 = False #4th Index
        player.hurt = False #5th Index
        player.defeated = False #6th Index

        player.living = True

        player.time = pygame.time.get_ticks()

        player.rect.x = x
        player.rect.y = y
   
    def victory_screen(player, target, screen):
      if target.health_points == 0:
        if player.number_controller == 1:
          outputted_text = "Player 1 Wins!"
        elif player.number_controller == 2:
          outputted_text = "Player 2 Wins!"
        
        font_victory = pygame.font.Font("font/Boxy-Bold.ttf", 40)
        font_restart = pygame.font.Font("font/Boxy-Bold.ttf", 30)
        
        
        victory_text = font_victory.render(outputted_text, True, (0, 0, 0))
        restart_text = font_restart.render("Press ESCAPE to restart the Game!", True, (0, 0, 0))
        screen.blit(victory_text, (315, 300))
        screen.blit(restart_text, (170, 350))

    def draw(player, surface): #Temporary to see whether they appear
        flipped_image = pygame.transform.flip(player.animate_image, player.turning, False)
        surface.blit(flipped_image, (player.rect.x - (player.scale * player.off[0]), player.rect.y - (player.scale * player.off[1])))
                            
    def image_loading(player, spritesheet, animateparts):
       counter = 0
       completed_animation = []
       for animate in animateparts:
        image_list = []
        for x in range(animate):
          adjusted_dimensions_x = x * player.dimensions
          adjusted_dimensions_y = counter * player.dimensions
          image = spritesheet.subsurface(adjusted_dimensions_x, adjusted_dimensions_y, player.dimensions, player.dimensions)
          scaled_image = player.dimensions * player.scale
          image_updated = pygame.transform.scale(image, (scaled_image, scaled_image))
          image_list.append(image_updated)
        counter = counter + 1
        completed_animation.append(image_list)
       return completed_animation

    #Allowing the player to change animations
    def update_animation(player):
       if player.health_points == 0:
          player.living = False
          player.update2(6)
       elif player.moving == True:
          player.update2(1)
       elif player.jumping == True:
          player.update2(2)
       elif player.attack1 == True:
          player.update2(3)
       elif player.attack2 == True:
          player.update2(4)
       elif player.hurt == True:
          player.update2(5)
       else:
          player.update2(0)


       timer = 100 # How fast the animation will be running
       maximum = len(player.animation_list[player.action_type])
       player.animate_image = player.animation_list[player.action_type][player.frame_part]
       if pygame.time.get_ticks() - player.time > timer:
          player.frame_part = player.frame_part + 1
          player.time = pygame.time.get_ticks()

       if player.frame_part >= maximum:
        if player.living == False: #Checking if player has been defeated
           player.frame_part = maximum - 1
        else:
         player.frame_part = 0
         if player.action_type == 3 or player.action_type == 4:
            player.attack_state = False
         if player.action_type == 5:
            player.hurt = False

    def update2(player, next_action_type):
       if player.action_type == next_action_type:
          player.action_type = player.action_type
       else:
          player.action_type = next_action_type
          player.frame_part = 0
          player.time = pygame.time.get_ticks()

    def movement(player, width, height, surface, opponent):
        up_down = 0
        left_right = 0
        move_speed = 7
        jump_height = 80
        gravity = 3
        checkJump = False
        key_pressed = pygame.key.get_pressed()
        adjusted_height = height - 250

        #Controls for Player 1
        if player.number_controller == 1 and player.living == True:
         if key_pressed[pygame.K_d]:
            left_right = left_right + move_speed
            player.moving = True
         elif key_pressed[pygame.K_a]:
            left_right = left_right - move_speed
            player.moving = True
         else:
            player.moving = False

         if key_pressed[pygame.K_w]:
           if checkJump == False and player.rect.y == 484:
             up_down = up_down - jump_height
             checkJump = True
             player.jumping = True
           else:
             player.jumping = False

         #Letting the Player Attack:
         if key_pressed[pygame.K_v]:
           if player.attack_state == False:
            player.attack1 = True
            player.attack = 5
            player.attacking(surface, opponent)
         elif key_pressed[pygame.K_b]:
           if player.attack_state == False:
            player.attack2 = True
            player.attack = 10
            player.attacking(surface, opponent)

        #Controls for Player 2
        if player.number_controller == 2 and player.living == True:
         if key_pressed[pygame.K_RIGHT]:
            left_right = left_right + move_speed
            player.moving = True
         elif key_pressed[pygame.K_LEFT]:
            left_right = left_right - move_speed
            player.moving = True
         else:
            player.moving = False

         if key_pressed[pygame.K_UP]:
           if checkJump == False and player.rect.y == 484:
             up_down = up_down - jump_height
             checkJump = True
             player.jumping = True
           else:
             player.jumping = False

         #Letting the Player Attack:
         if key_pressed[pygame.K_9]:
           if player.attack_state == False:
            player.attack1 = True
            player.attack = 5
            player.attacking(surface, opponent)
         elif key_pressed[pygame.K_0]:
           if player.attack_state == False:
            player.attack2 = True
            player.attack = 10
            player.attacking(surface, opponent)


        #Checking Direction of the Sprite
        if opponent.rect.x < player.rect.x:
           player.turning = True
        elif opponent.rect.x > player.rect.x:
           player.turning = False
        else:
           player.turning = False

        if player.rect.y == 484:
          checkJump == False

        #Outside due to constantly changing and updating
        up_down = up_down + gravity
        player.rect.x = player.rect.x + left_right
        player.rect.y = player.rect.y + up_down

      #Stopping Champion going off screensurface
        if player.rect.left + left_right < 0:
          player.rect.x = 0
        elif player.rect.right + left_right > 1000:
          player.rect.x = width - player.rect.width
        elif player.rect.bottom + up_down > adjusted_height:
           player.rect.y = adjusted_height - player.rect.height

    def attacking(player, surface, opponent):
       adjusted_width = player.rect.width - (2 * player.turning * player.rect.width)
       attack_size = pygame.Rect(player.rect.x, player.rect.y, adjusted_width, player.rect.height)
       pygame.draw.rect(surface, (50, 250, 0), attack_size)
       player.attack_state = True

      #Variable to check when the attack collides with the opponent
       collision_opponent = attack_size.colliderect(opponent.rect)

       if collision_opponent:
          print("A Collision will occur")
          opponent.health_points = opponent.health_points - 20
          print(opponent.health_points)
          opponent.hurt = True