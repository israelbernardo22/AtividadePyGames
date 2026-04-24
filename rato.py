import sys
import pygame
import random

FPS = 60
W_WIDTH, W_HEIGHT = 700, 500
WHITE  = (255, 255, 255)
BLACK  = (0, 0, 0)
GRAY   = (180, 180, 180)
DARK_GRAY = (80, 80, 80)
PINK   = (255, 182, 193)
YELLOW = (255, 210, 0)
YELLOW2= (200, 150, 0)

pygame.init()
SCREEN = pygame.display.set_mode((W_WIDTH, W_HEIGHT))
pygame.display.set_caption("Rato em Busca do Queijo")
clock = pygame.time.Clock()
font  = pygame.font.SysFont("segoeui", 24, bold=True)

def make_rato():
    s = pygame.Surface((60, 60), pygame.SRCALPHA)
    pygame.draw.ellipse(s, GRAY,      (10, 28, 40, 24))   
    pygame.draw.circle(s, GRAY,       (30, 22), 14)       
    pygame.draw.circle(s, GRAY,       (19,  7),  9)        
    pygame.draw.circle(s, PINK,       (19,  7),  6)
    pygame.draw.circle(s, GRAY,       (41,  7),  9)        
    pygame.draw.circle(s, PINK,       (41,  7),  6)
    pygame.draw.circle(s, BLACK,      (25, 19),  3)        
    pygame.draw.circle(s, BLACK,      (35, 19),  3)        
    pygame.draw.circle(s, WHITE,      (24, 18),  1)        
    pygame.draw.circle(s, WHITE,      (34, 18),  1)
    pygame.draw.circle(s, PINK,       (30, 26),  2)        
    pygame.draw.line(s, DARK_GRAY,    (28, 26), (14, 24),  1)  
    pygame.draw.line(s, DARK_GRAY,    (28, 27), (14, 29),  1)
    pygame.draw.line(s, DARK_GRAY,    (32, 26), (46, 24),  1)
    pygame.draw.line(s, DARK_GRAY,    (32, 27), (46, 29),  1)
    pygame.draw.lines(s, GRAY, False, [(50, 38), (58, 48), (52, 56)], 3)  
    return s

def make_queijo():
    s = pygame.Surface((54, 50), pygame.SRCALPHA)
    pts = [(27, 2), (2, 48), (52, 48)]
    pygame.draw.polygon(s, YELLOW,  pts)
    pygame.draw.polygon(s, YELLOW2, pts, 2)
    pygame.draw.circle(s, YELLOW2, (27, 38), 5)
    pygame.draw.circle(s, YELLOW2, (16, 44), 4)
    pygame.draw.circle(s, YELLOW2, (38, 43), 4)
    return s

rato_img   = make_rato()
queijo_img = make_queijo()

rato_rect   = rato_img.get_rect(center=(W_WIDTH // 2, W_HEIGHT // 2))
queijo_rect = queijo_img.get_rect()

def place_queijo():
    margin = 60
    for _ in range(100):
        cx = random.randint(margin, W_WIDTH - margin)
        cy = random.randint(margin, W_HEIGHT - margin)
        queijo_rect.center = (cx, cy)
        if not queijo_rect.colliderect(rato_rect.inflate(80, 80)):
            return

place_queijo()

score       = 0
speed       = 5
facing_left = False


while True:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rato_rect.move_ip(-speed, 0)
        facing_left = True
    if keys[pygame.K_RIGHT]:
        rato_rect.move_ip(speed, 0)
        facing_left = False
    if keys[pygame.K_UP]:
        rato_rect.move_ip(0, -speed)
    if keys[pygame.K_DOWN]:
        rato_rect.move_ip(0, speed)

    rato_rect.clamp_ip(pygame.Rect(0, 0, W_WIDTH, W_HEIGHT))

    if rato_rect.colliderect(queijo_rect):
        score += 1
        place_queijo()

    SCREEN.fill(WHITE)
    SCREEN.blit(queijo_img, queijo_rect)
    img = pygame.transform.flip(rato_img, True, False) if facing_left else rato_img
    SCREEN.blit(img, rato_rect)
    SCREEN.blit(font.render(f"Queijos: {score}", True, BLACK), (10, 10))
    pygame.display.flip()
