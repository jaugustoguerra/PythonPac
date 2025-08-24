import pygame
import random

# Inicializar o Pygame
pygame.init()

# Configurações da tela
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pac-Man')

# Cores
black = (0, 0, 0)
yellow = (255, 255, 0)
blue = (0, 0, 255)
gold = (255, 215, 0)

# Configurações do Pac-Man
pacman_size = 50
pacman_x = screen_width // 2
pacman_y = screen_height // 2
pacman_speed = 5

# Configurações do Fantasma
ghost_size = 50
ghost_x = random.randint(0, screen_width - ghost_size)
ghost_y = random.randint(0, screen_height - ghost_size)
ghost_speed = 3

# Configurações das Moedas
coin_size = 20
num_coins = 10
coins = []
for _ in range(num_coins):
    coin_x = random.randint(0, screen_width - coin_size)
    coin_y = random.randint(0, screen_height - coin_size)
    coins.append((coin_x, coin_y))

# Pontuação
score = 0

# Fonte para exibir a pontuação
font = pygame.font.Font(None, 36)

# Loop do jogo
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movimento do Pac-Man
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        pacman_x -= pacman_speed
    if keys[pygame.K_RIGHT]:
        pacman_x += pacman_speed
    if keys[pygame.K_UP]:
        pacman_y -= pacman_speed
    if keys[pygame.K_DOWN]:
        pacman_y += pacman_speed

    # Atualizar posição do fantasma
    if ghost_x < pacman_x:
        ghost_x += ghost_speed
    elif ghost_x > pacman_x:
        ghost_x -= ghost_speed
    if ghost_y < pacman_y:
        ghost_y += ghost_speed
    elif ghost_y > pacman_y:
        ghost_y -= ghost_speed

    # Verificar colisão com o fantasma
    if (pacman_x < ghost_x + ghost_size and
        pacman_x + pacman_size > ghost_x and
        pacman_y < ghost_y + ghost_size and
        pacman_y + pacman_size > ghost_y):
        print("Pac-Man foi pego!")
        running = False

    # Verificar colisão com as moedas
    coins = [coin for coin in coins if not (
        pacman_x < coin[0] + coin_size and
        pacman_x + pacman_size > coin[0] and
        pacman_y < coin[1] + coin_size and
        pacman_y + pacman_size > coin[1]
    )]

    # Atualizar pontuação
    score = num_coins - len(coins)

    # Desenhar na tela
    screen.fill(black)
    pygame.draw.rect(screen, yellow, (pacman_x, pacman_y, pacman_size, pacman_size))
    pygame.draw.rect(screen, blue, (ghost_x, ghost_y, ghost_size, ghost_size))
    
    for coin in coins:
        pygame.draw.rect(screen, gold, (coin[0], coin[1], coin_size, coin_size))
    
    # Exibir a pontuação
    score_text = font.render(f'Score: {score}', True, gold)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

    # Configurar a taxa de atualização
    pygame.time.Clock().tick(30)

pygame.quit()
