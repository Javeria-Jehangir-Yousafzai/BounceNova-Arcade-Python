import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("NEON BOUNCE - Classic Arcade")

# Colors
BLACK = (10, 10, 20)
NEON_BLUE = (0, 200, 255)
NEON_PURPLE = (180, 0, 255)
WHITE = (255, 255, 255)

# Clock and FPS
clock = pygame.time.Clock()
FPS = 60

# Fonts
font = pygame.font.SysFont("Arial", 28, bold=True)
title_font = pygame.font.SysFont("Arial", 45, bold=True)

# Paddle settings
paddle_width = 120
paddle_height = 15
paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 60
paddle_speed = 8

# Ball settings
ball_radius = 12
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 3
ball_speed_y = 3

# Game variables
score = 0
game_over = False
running = True


# Function to draw glowing ball
def draw_glow_circle(surface, color, position, radius):

    for i in range(5, 0, -1):

        glow_surface = pygame.Surface(
            (radius * 4, radius * 4),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            glow_surface,
            (*color, 25),
            (radius * 2, radius * 2),
            radius + i * 4
        )

        surface.blit(
            glow_surface,
            (
                position[0] - radius * 2,
                position[1] - radius * 2
            )
        )

    pygame.draw.circle(surface, color, position, radius)


# Function to reset game
def reset_game():

    global ball_x, ball_y
    global ball_speed_x, ball_speed_y
    global paddle_x, score, game_over

    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2

    ball_speed_x = random.choice([-3, 3])
    ball_speed_y = 3

    paddle_x = WIDTH // 2 - paddle_width // 2

    score = 0
    game_over = False


# Main game loop
while running:

    clock.tick(FPS)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r and game_over:
                reset_game()

    # Background
    screen.fill(BLACK)

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if not game_over:

        if keys[pygame.K_LEFT]:
            paddle_x -= paddle_speed

        if keys[pygame.K_RIGHT]:
            paddle_x += paddle_speed

        # Keep paddle inside screen
        paddle_x = max(
            0,
            min(WIDTH - paddle_width, paddle_x)
        )

        # Move ball
        ball_x += ball_speed_x
        ball_y += ball_speed_y

        # Left and right wall collision
        if ball_x - ball_radius <= 0:
            ball_speed_x = abs(ball_speed_x)

        elif ball_x + ball_radius >= WIDTH:
            ball_speed_x = -abs(ball_speed_x)

        # Top wall collision
        if ball_y - ball_radius <= 0:
            ball_speed_y = abs(ball_speed_y)

        # Paddle collision
        if (
            ball_speed_y > 0
            and ball_y + ball_radius >= paddle_y
            and ball_y - ball_radius <= paddle_y + paddle_height
            and paddle_x <= ball_x <= paddle_x + paddle_width
        ):

            ball_speed_y = -abs(ball_speed_y)

            score += 1

            # Increase speed after every 5 points
            if score % 5 == 0:

                ball_speed_x *= 1.1
                ball_speed_y *= 1.1

        # Game over condition
        if ball_y - ball_radius > HEIGHT:
            game_over = True

    # Draw paddle glow
    pygame.draw.rect(
        screen,
        NEON_PURPLE,
        (
            paddle_x - 5,
            paddle_y - 5,
            paddle_width + 10,
            paddle_height + 10
        ),
        border_radius=10
    )

    # Draw paddle
    pygame.draw.rect(
        screen,
        NEON_BLUE,
        (
            paddle_x,
            paddle_y,
            paddle_width,
            paddle_height
        ),
        border_radius=8
    )

    # Draw ball
    draw_glow_circle(
        screen,
        NEON_BLUE,
        (int(ball_x), int(ball_y)),
        ball_radius
    )

    # Display title
    title = title_font.render(
        "NEON BOUNCE",
        True,
        NEON_BLUE
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 25)
    )

    # Display score
    score_text = font.render(
        f"SCORE: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (20, 20))

    # Display controls
    controls = pygame.font.SysFont(
        "Arial", 16
    ).render(
        "Use LEFT and RIGHT arrows to move",
        True,
        WHITE
    )

    screen.blit(
        controls,
        (WIDTH // 2 - controls.get_width() // 2, HEIGHT - 25)
    )

    # Game over screen
    if game_over:

        over_text = title_font.render(
            "GAME OVER",
            True,
            NEON_PURPLE
        )

        final_score = font.render(
            f"YOUR SCORE: {score}",
            True,
            WHITE
        )

        restart_text = font.render(
            "Press R to Restart",
            True,
            NEON_BLUE
        )

        screen.blit(
            over_text,
            (
                WIDTH // 2 - over_text.get_width() // 2,
                HEIGHT // 2 - 70
            )
        )

        screen.blit(
            final_score,
            (
                WIDTH // 2 - final_score.get_width() // 2,
                HEIGHT // 2
            )
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 50
            )
        )

    # Update display
    pygame.display.flip()


# Close game
pygame.quit()
sys.exit()
