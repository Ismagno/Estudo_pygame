import pygame, random

pygame.init()

tamanho = largura, altura = 800, 600
raquete_esquerda = pygame.Rect(25, (altura // 2), 20, 100)
fundo = (0, 0, 0)
bola_cor = (255, 255, 255)
raquete_cor = (179,235,242)
clock = pygame.time.Clock()

tela = pygame.display.set_mode(tamanho)
pygame.display.set_caption("JOGO DA RAQUETE")
velocidade = 7
x,y, raio = largura // 2 , altura // 2, 15
vel_x, vel_y = random.choice(-4, 4), random.choice(-4, 4)

rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: rodando = False
    
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_UP] and raquete_esquerda.top > 0:
        raquete_esquerda.y -= velocidade
    if teclas[pygame.K_DOWN] and raquete_esquerda.bottom < altura:
        raquete_esquerda.y += velocidade
    
    x += vel_x
    y += vel_y
    
    if x + raio > largura:
        vel_x *= -1
    if y + raio > altura or y - raio < 0 :
        y = altura // 2
        x = largura // 2

    tela.fill(fundo)
    pygame.draw.rect(tela, raquete_cor, raquete_esquerda, border_radius=8)
    pygame.draw.circle(tela, bola_cor, (x,y),raio)
    pygame.display.flip()
    clock.tick(60)

    
pygame.quit()
