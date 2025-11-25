import pygame
pygame.init()


WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lightbulb On/Off")


YELLOW = (255, 230, 100)
GREY = (180, 180, 180)
DARK = (40, 40, 40)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


light_on = False

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                light_on = not light_on

    screen.fill((30, 30, 30)) 

    
    bulb_colour = YELLOW if light_on else GREY

    
    pygame.draw.circle(screen, bulb_colour, (250, 200), 80)

    
    if light_on:
        pygame.draw.circle(screen, (255, 255, 150), (250, 200), 120, width=5)

    
    pygame.draw.rect(screen, DARK, (210, 260, 80, 80))
    pygame.draw.rect(screen, BLACK, (210, 260, 80, 80), 3)

    
    font = pygame.font.SysFont(None, 30)
    msg = "Press SPACE to turn light ON/OFF"
    text = font.render(msg, True, WHITE)
    screen.blit(text, (80, 420))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
