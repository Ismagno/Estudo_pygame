import random
import pygame

pygame.init()

# Configurações iniciais
tamanho = largura, altura = 800, 600
preto = (0, 0, 0)
cor_bola = (255, 255, 255)
vel_x, vel_y = 5, 3
raio = 20

# Criação da janela
tela = pygame.display.set_mode(tamanho)
pygame.display.set_caption("Bolinha Games")
clock = pygame.time.Clock()

# Posição inicial no centro
x = largura // 2
y = altura // 2

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    # Movimento
    x += vel_x
    y += vel_y

    # Colisão horizontal
    if x - raio <= 0:
        x = raio  # reposiciona exatamente na borda
        vel_x *= -1
        vel_x += 1 if vel_x > 0 else -1  # aumenta ou diminui mantendo direção
        cor_bola = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        
    elif x + raio >= largura:
        x = largura - raio
        vel_x *= -1
        vel_x += 1 if vel_x > 0 else -1
        cor_bola = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
    
    # Colisão vertical
    if y - raio <= 0:
        y = raio
        vel_y *= -1
        vel_y += 1 if vel_y > 0 else -1
        cor_bola = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        
    elif y + raio >= altura:
        y = altura - raio
        vel_y *= -1
        vel_y += 1 if vel_y > 0 else -1
        cor_bola = (random.randint(0,255), random.randint(0,255), random.randint(0,255))

    # Desenho
    tela.fill(preto)
    pygame.draw.circle(tela, cor_bola, (x, y), raio)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
