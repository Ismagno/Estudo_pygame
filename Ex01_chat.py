import random
import pygame
import sys

pygame.init() #iniciar o progama

cor = ((random.randint(0,255)),(random.randint(0,255)),(random.randint(0,255)))
tamanho = largura, altura = 800, 600

tela = pygame.display.set_mode(tamanho)
pygame.display.set_caption("Tela que muda de cor")

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    tela.fill(cor)
    pygame.display.flip()


    


