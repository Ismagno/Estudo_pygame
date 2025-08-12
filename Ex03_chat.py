import random
import pygame

pygame.init()

tamanho = largura, altura = 800, 600
preto = (0, 0, 0)
cor_bola = (255, 255, 255)
bola_pos = (largura // 2, altura // 2)
velocidade = [5, 3]

tela = pygame.display.set_mode(tamanho)
pygame.display.set_caption("Bolinha Games")
clock = pygame.time.Clock()

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: rodando = False
    
    tela.fill(preto)
    pygame.draw.circle(tela, cor_bola, bola_pos, 20)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
