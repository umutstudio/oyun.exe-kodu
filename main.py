
import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survivor Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Player
player_pos = [WIDTH//2, HEIGHT//2]
player_speed = 5
player_hp = 100

# Bullets
bullets = []

# Enemies
enemies = []

score = 0
game_over = False

def spawn_enemy():
    side = random.choice(["top", "bottom", "left", "right"])
    if side == "top":
        return [random.randint(0, WIDTH), 0]
    if side == "bottom":
        return [random.randint(0, WIDTH), HEIGHT]
    if side == "left":
        return [0, random.randint(0, HEIGHT)]
    return [WIDTH, random.randint(0, HEIGHT)]

def draw_text(text, x, y):
    img = font.render(text, True, (255,255,255))
    screen.blit(img, (x,y))

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not game_over:
        # Movement
        if keys[pygame.K_w]: player_pos[1] -= player_speed
        if keys[pygame.K_s]: player_pos[1] += player_speed
        if keys[pygame.K_a]: player_pos[0] -= player_speed
        if keys[pygame.K_d]: player_pos[0] += player_speed

        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Shoot auto
        if pygame.time.get_ticks() % 200 < 10:
            dx = mouse_x - player_pos[0]
            dy = mouse_y - player_pos[1]
            dist = math.hypot(dx, dy)
            if dist != 0:
                dx /= dist
                dy /= dist
                bullets.append([player_pos[0], player_pos[1], dx, dy])

        # Move bullets
        for b in bullets[:]:
            b[0] += b[2]*10
            b[1] += b[3]*10
            if b[0] < 0 or b[0] > WIDTH or b[1] < 0 or b[1] > HEIGHT:
                bullets.remove(b)

        # Spawn enemies
        if random.random() < 0.02:
            enemies.append(spawn_enemy())

        # Move enemies
        for e in enemies[:]:
            dx = player_pos[0] - e[0]
            dy = player_pos[1] - e[1]
            dist = math.hypot(dx, dy)
            if dist != 0:
                dx /= dist
                dy /= dist
            e[0] += dx * 2
            e[1] += dy * 2

            # Hit player
            if abs(e[0]-player_pos[0]) < 20 and abs(e[1]-player_pos[1]) < 20:
                player_hp -= 1

        # Bullet hit
        for e in enemies[:]:
            for b in bullets[:]:
                if abs(e[0]-b[0]) < 10 and abs(e[1]-b[1]) < 10:
                    enemies.remove(e)
                    bullets.remove(b)
                    score += 1
                    break

        if player_hp <= 0:
            game_over = True

    # Draw
    screen.fill((20, 20, 30))

    # Player
    pygame.draw.circle(screen, (0, 200, 255), player_pos, 15)

    # Bullets
    for b in bullets:
        pygame.draw.circle(screen, (255, 255, 0), (int(b[0]), int(b[1])), 5)

    # Enemies
    for e in enemies:
        pygame.draw.rect(screen, (255, 50, 50), (e[0], e[1], 20, 20))

    # UI
    draw_text(f"HP: {player_hp}", 10, 10)
    draw_text(f"Score: {score}", 10, 40)

    if game_over:
        draw_text("GAME OVER", WIDTH//2-80, HEIGHT//2)
        draw_text("R bas restart", WIDTH//2-100, HEIGHT//2 + 40)

        if keys[pygame.K_r]:
            player_hp = 100
            enemies.clear()
            bullets.clear()
            score = 0
            game_over = False

    pygame.display.flip()

pygame.quit()
