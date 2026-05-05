import pygame
from sys import exit
from Menu import inicio
from final import ganador, perdedor


pygame.init()

screen = pygame.display.set_mode((1000,500))

inicio(screen)

def jugar(screen):
    #nave
    ship = pygame.image.load("Proyecto de competencias/images and resources/yct20hubfk061.png")
    ship = pygame.transform.scale(ship, (70,70))    
    ship_x = 465
    ship_y = 400
    #vida del usuario  
    vida = 3
    #mostrar vida en pantalla 
    vida_p = pygame.font.SysFont(None, 30)




    #nave enemiga
    enemy = pygame.image.load("Proyecto de competencias/images and resources/nave enemiga.png")
    enemy = pygame.transform.scale(enemy , (200, 200))
    enemy_x = 400 
    enemy_y = 0
    enemy_speed = 0.5
    attack_speed = 0
    #vida del enemigo   
    e_vida = 10
    #mostrar vida enemiga en pantalla
    e_vida_p = pygame.font.SysFont(None,30)
    


    #disparo
    bullet = pygame.image.load("Proyecto de competencias/images and resources/disparo.png")
    bullet = pygame.transform.scale(bullet , (10,10))
    bullets = []
    #sonido de disparo jugador
    hit_sound = pygame.mixer.Sound("Proyecto de competencias/Sonidos/jugador.wav")



    #enemy bullets
    e_bullet = pygame.image.load("Proyecto de competencias/images and resources/bala_enemiga.png")
    e_bullet = pygame.transform.scale(e_bullet,(40,40))
    e_bullets = []
    #sonido de disparo enemigo
    e_hit_sound = pygame.mixer.Sound("Proyecto de competencias/Sonidos/enemigo.wav")

    #sonidos de juego 
    p_fase = pygame.mixer.Sound("Proyecto de competencias/Sonidos/primera_fase.wav")
    s_fase = pygame.mixer.Sound("Proyecto de competencias/Sonidos/segunda_fase.wav")
    
    p_fase.play(-1)
    segunda_fase_activa = False

    while True:

        #activacion de sonido de segunda fase 
        if e_vida <= 5 and segunda_fase_activa == False:
            p_fase.stop()
            s_fase.play(-1)
            segunda_fase_activa = True
        
            
        #hitbox nave
        ship_rect = ship.get_rect(topleft = (ship_x, ship_y))

        #hitbox disparo enemigo
        for bullet_pos in e_bullets [:] : #crea una copia de la lista de balas en pantalla para no romper el for 
            e_bullet_rect = e_bullet.get_rect(topleft = (bullet_pos [0], bullet_pos[1]))
            
            #remover disparos despues de haber colisionado
            if ship_rect.colliderect(e_bullet_rect):
                hit_sound.play()
                e_bullets.remove(bullet_pos)
                vida = vida - 1
                if vida <= 0: 
                   p_fase.stop()
                   s_fase.stop()
                   perdedor(screen)
                   return

        #hitbox nave enemiga 
        enemy_rect = enemy.get_rect(topleft = (enemy_x, enemy_y))

        #hitbox del disparo del usuario 
        for bullet_pos in bullets [:] :
            bullet_rect = bullet.get_rect (topleft = (bullet_pos[0], bullet_pos[1])) #creamos hitbox
            if enemy_rect.colliderect(bullet_rect):
                e_hit_sound.play()
                bullets.remove(bullet_pos)
                e_vida = e_vida - 1
                if e_vida <= 0:
                    p_fase.stop()
                    s_fase.stop()
                    ganador(screen)
                    return



        #movimiento de nave
        keys = pygame.key.get_pressed()
        if keys [pygame.K_a]:
            ship_x = ship_x - 0.5
        if keys [pygame.K_d]:
            ship_x = ship_x + 0.5
        if keys [pygame.K_w]:
            ship_y = ship_y - 0.5
        if keys [pygame.K_s]:
            ship_y = ship_y + 0.5
        
        #limites de nave 
        if ship_x < 0:
            ship_x = 0

        if ship_x > 930:
            ship_x = 930
        
        if ship_y < 230:
            ship_y = 230

        if ship_y > 430:
            ship_y = 430

        
        #movimiento del enemigo 
        # velocidad base según vida
        if e_vida <= 5:
            speed_value = 1.2
        else:
            speed_value = 0.5

        # mantener dirección
        if enemy_speed > 0:
            enemy_speed = speed_value
        else:
            enemy_speed = -speed_value

        # mover
        enemy_x += enemy_speed

        # rebotar en bordes
        if enemy_x >= 800:
            enemy_speed = -speed_value

        if enemy_x <= 0:
            enemy_speed = speed_value
                    

        #movimineto de la bala 
        for bullet_pos in bullets :
            bullet_pos [1] = bullet_pos [1] - 1

        #movimiento de la bala del enemigo
        for bullet_pos in e_bullets :
            bullet_pos [1] = bullet_pos[1] + 1

        #velocidad de ataque del enemigo
        
        # velocidad de disparo según vida
        if e_vida <= 5:
            attack_rate = 0.7
        else:
            attack_rate = 0.2

        attack_speed += attack_rate

        if attack_speed > 120:
            e_bullets.append([enemy_x + 93, enemy_y + 197])
            attack_speed = 0

        #texto de vida de los jugadores     
        vida_text = vida_p.render("Vidas: " + str(vida), True, (255,255,255))
        e_vida_text = e_vida_p.render("vida enemiga: " + str(e_vida), True, (255,255,255))


        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullets.append([ship_x + 25, ship_y])
            


            if event.type == pygame.QUIT:
                pygame.quit()   
                exit()




        #DIBUJANDO EN PANTALLA################################### 
                
        screen.fill((0,0,0))

        #muestra la nave en pantalla
        screen.blit(ship,(ship_x,ship_y))
        # muestra la bala en pantalla
        for bullet_pos in bullets: 
            screen.blit(bullet, bullet_pos)

        #muestra nave enemiga en la pantalla 
        screen.blit(enemy, (enemy_x, enemy_y))
        
        #muestra el disparo enemigo en pantalla
        for bullet_pos in e_bullets: 
            screen.blit(e_bullet, bullet_pos)

        screen.blit(vida_text, (850, 450))
        screen.blit(e_vida_text, (50, 450))


        pygame.display.update()

inicio(screen)

while True:
    jugar(screen)

    #explicar coordenadas que usa pygame y como funciona 
    #explicar como funcioan la impresion, como funciona la velocidad y fisicas del juego
    #explicar funciones utilizadas del codigo 
    #conclusiones = hablar sobre los logros conseguidos del proyecto 

