import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE
FPS = 10

# Цвета (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_GREEN = (0, 150, 0)

# Настройки окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

def draw_grid():
    """Рисует сетку для наглядности (опционально)"""
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))

def show_score(score):
    """Отображает текущий счёт"""
    text = font.render(f"Счёт: {score}", True, WHITE)
    screen.blit(text, (10, 10))

def game_over_screen(score):
    """Экран окончания игры"""
    screen.fill(BLACK)
    text1 = font.render(f"Игра окончена! Ваш счёт: {score}", True, WHITE)
    text2 = font.render("Нажмите R для новой игры или Q для выхода", True, WHITE)
    text_rect1 = text1.get_rect(center=(WIDTH//2, HEIGHT//2 - 20))
    text_rect2 = text2.get_rect(center=(WIDTH//2, HEIGHT//2 + 20))
    screen.blit(text1, text_rect1)
    screen.blit(text2, text_rect2)
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    waiting = False
                    return True   # начать заново
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
        clock.tick(10)

def get_random_food(snake):
    """Генерирует случайную позицию еды, не попадающую на змейку"""
    while True:
        x = random.randint(0, GRID_WIDTH - 1)
        y = random.randint(0, GRID_HEIGHT - 1)
        if (x, y) not in snake:
            return (x, y)

def main():
    # Начальные параметры
    snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
    direction = (1, 0)   # вправо
    next_direction = direction
    food = get_random_food(snake)
    score = 0
    running = True

    while running:
        # Обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, 1):
                    next_direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    next_direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1, 0):
                    next_direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    next_direction = (1, 0)
                elif event.key == pygame.K_ESCAPE:
                    running = False

        direction = next_direction
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        # Проверка столкновения со стенами
        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
            new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
            if game_over_screen(score):
                return main()   # перезапуск игры
            else:
                return

        # Проверка, съела ли змейка еду
        ate_food = (new_head == food)

        # Движение
        if ate_food:
            snake.insert(0, new_head)
            score += 1
            food = get_random_food(snake)
        else:
            snake.insert(0, new_head)
            snake.pop()

        # Проверка столкновения с собой
        if snake[0] in snake[1:]:
            if game_over_screen(score):
                return main()
            else:
                return

        # Отрисовка
        screen.fill(BLACK)
        draw_grid()

        # Рисуем еду
        fx, fy = food
        pygame.draw.rect(screen, RED,
                         (fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE))

        # Рисуем змейку
        for i, (sx, sy) in enumerate(snake):
            color = DARK_GREEN if i == 0 else GREEN
            pygame.draw.rect(screen, color,
                             (sx * CELL_SIZE, sy * CELL_SIZE, CELL_SIZE, CELL_SIZE))

        show_score(score)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()