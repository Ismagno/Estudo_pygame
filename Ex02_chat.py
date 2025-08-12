import random
import pygame

pygame.init() #iniciar o progama


size = largura, altura = 800, 600
preto = (0, 0, 0)
vermelho = (255, 0, 0)
box = pygame.Rect((largura//2),(altura//2), 50, 50)
velocidade = [0, 0]

tela = pygame.display.set_mode(size) 
pygame.display.set_caption("Quadradinho Games")
clock = pygame.time.Clock()

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    box = box.move(velocidade)

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_RIGHT]:
        if velocidade[0] < 0:
            velocidade[0] *= -1
        elif velocidade [0] == 0:
            velocidade[0] = 5
    elif teclas[pygame.K_LEFT]:
        if velocidade[0] > 0:
            velocidade[0] *= -1
        elif velocidade [0] == 0:
            velocidade[0] = -5
    if teclas[pygame.K_DOWN]:
        if velocidade[1] < 0:
            velocidade[1] *= -1
        elif velocidade [1] == 0:
            velocidade[1] = 5
    elif teclas[pygame.K_UP]:
        if velocidade[1] > 0:
            velocidade[1] *= -1
        elif velocidade [1] == 0:
            velocidade[1] = -5     
    if box.top <= 0 or box.bottom >= altura:
        velocidade[1] *= -1
        vermelho = ((random.randint(0,255)),(random.randint(0,255)),(random.randint(0,255)))
    elif box.left <= 0 or box.right >= largura:
        velocidade[0] *= -1
        vermelho = ((random.randint(0,255)),(random.randint(0,255)),(random.randint(0,255)))       
        

    tela.fill(preto)
    pygame.draw.rect(tela, vermelho, box, border_radius=2)
    pygame.display.flip()
    
    clock.tick(60)

pygame.quit()
