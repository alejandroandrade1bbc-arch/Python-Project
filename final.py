import pygame
from sys import exit 



def ganador(screen):

    titulo_style = pygame.font.SysFont(None, 80)
    texto = pygame.font.SysFont(None, 40)
    sonido_menu = pygame.mixer.Sound("Proyecto de competencias/Sonidos/Menu.wav")
    sonido_menu.play(-1)

    while True: 

        
        for event in pygame.event.get():
           
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()


            if event.type == pygame.MOUSEBUTTONDOWN:
                sonido_menu.stop()
                return
            
        screen.fill ((0,0,0))
        titulo = titulo_style.render("Destruiste la amenaza", True, (255,255,255))
        click_text = texto.render("Click volver a empezar", True, (255,255,255))

        titulo_rect = titulo.get_rect(center=(500,200))
        click_rect = click_text.get_rect(center=(500,300))

        #GET RECT crea un rectangulo invisible que sirve para centrar el texto, mas adelante servira para hacer las hitbox de los objetos en el juego 
        #Blit dibuja la imagen en la pantalla 
        
        screen.blit(titulo, titulo_rect) 
        screen.blit(click_text, click_rect)

        pygame.display.update()

def perdedor(screen):

    titulo_style = pygame.font.SysFont(None, 80)
    texto = pygame.font.SysFont(None, 40)
    sonido_menu = pygame.mixer.Sound("Proyecto de competencias/Sonidos/Menu.wav")
    sonido_menu.play(-1)

    while True: 

        
        for event in pygame.event.get():
           
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()


            if event.type == pygame.MOUSEBUTTONDOWN:
                sonido_menu.stop()
                return
            
        screen.fill ((0,0,0))
        titulo = titulo_style.render("SU NAVE HA SIDO DESTRUIDA", True, (255,255,255))
        click_text = texto.render("Click para volver a empezar", True, (255,255,255))

        titulo_rect = titulo.get_rect(center=(500,200))
        click_rect = click_text.get_rect(center=(500,300))

        #GET RECT crea un rectangulo invisible que sirve para centrar el texto, mas adelante servira para hacer las hitbox de los objetos en el juego 
        #Blit dibuja la imagen en la pantalla 
        
        screen.blit(titulo, titulo_rect) 
        screen.blit(click_text, click_rect)

        pygame.display.update()
