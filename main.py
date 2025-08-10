import pygame

# Initialize Pygame
pygame.init()

# Set up the game window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mario")

# Set up game objects
mario_image = pygame.image.load("mario.png")
mario_rect = mario_image.get_rect()
mario_rect.x = SCREEN_WIDTH / 2 - mario_rect.width / 2
mario_rect.y = SCREEN_HEIGHT - mario_rect.height - 50

ground_rect = pygame.Rect(0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50)

obstacle_image = pygame.image.load("obstacle.png")
obstacle_rect = obstacle_image.get_rect()
obstacle_rect.x = SCREEN_WIDTH
obstacle_rect.y = SCREEN_HEIGHT - 100

# Set up game variables
is_running = True
is_jumping = False
jump_vel = 0
gravity = 0.5
obstacle_speed = 5
score = 0
font = pygame.font.Font(None, 30)

# Define game functions
def update():
    global jump_vel, is_jumping, score
    mario_rect.y += jump_vel
    jump_vel += gravity
    if mario_rect.bottom >= ground_rect.top:
        mario_rect.bottom = ground_rect.top
        is_jumping = False
        jump_vel = 0
    obstacle_rect.x -= obstacle_speed
    if obstacle_rect.right < 0:
        obstacle_rect.x = SCREEN_WIDTH
        score += 1

def draw():
    screen.fill((135, 206, 250))
    pygame.draw.rect(screen, (34, 139, 34), ground_rect)
    screen.blit(mario_image, mario_rect)
    screen.blit(obstacle_image, obstacle_rect)
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    pygame.display.flip()

# Main game loop
clock = pygame.time.Clock()
while is_running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not is_jumping:
                is_jumping = True
                jump_vel = -20
                obstacle_speed = obstacle_speed+0.5
    # Update game objects
    update()

    # Draw game objects
    draw()

    # Check for collision
    if mario_rect.colliderect(obstacle_rect):
        is_running = False

    # Set the game clock
    clock.tick(60)

# Clean up Pygame
# pygame.quit()