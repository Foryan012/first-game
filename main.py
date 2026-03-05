import pygame
import sys

# Инициализация Pygame
pygame.init()

# Настройки экрана
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Викторина")

# Цвета (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (100, 149, 237)
GREEN = (60, 179, 113)
RED = (255, 99, 71)
DARK_GRAY = (169, 169, 169)

# Шрифты
font_large = pygame.font.Font(None, 74)
font_medium = pygame.font.Font(None, 48)
font_small = pygame.font.Font(None, 36)

# Набор вопросов (можно расширить)
questions = [
    {
        "question": "Столица Франции?",
        "options": ["Берлин", "Мадрид", "Париж", "Рим"],
        "correct": 2  # индекс правильного ответа (0-3)
    },
    {
        "question": "Сколько планет в Солнечной системе?",
        "options": ["7", "8", "9", "10"],
        "correct": 1
    },
    {
        "question": "Кто написал 'Войну и мир'?",
        "options": ["Достоевский", "Толстой", "Чехов", "Пушкин"],
        "correct": 1
    },
    {
        "question": "Какой химический элемент обозначается как 'O'?",
        "options": ["Золото", "Кислород", "Серебро", "Водород"],
        "correct": 1
    }
]

# Состояния игры
MENU = 0
GAME = 1
RESULT = 2
GAMEOVER = 3

# Переменные игры
game_state = MENU  # текущее состояние
current_question = 0  # индекс текущего вопроса
score = 0  # количество правильных ответов
selected_option = -1  # выбранный вариант (для отображения результата)
show_result_message = ""  # сообщение о результате


def draw_text(text, font, color, x, y, center=True):
    """Утилита для отрисовки текста (центрирование по умолчанию)."""
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    screen.blit(text_surface, text_rect)


def draw_button(text, font, color, rect, hover=False):
    """Отрисовка кнопки с текстом."""
    if hover:
        pygame.draw.rect(screen, DARK_GRAY, rect, border_radius=10)
    else:
        pygame.draw.rect(screen, GRAY, rect, border_radius=10)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=10)
    draw_text(text, font, BLACK, rect.centerx, rect.centery)


def main_menu():
    """Отрисовка главного меню."""
    screen.fill(WHITE)
    draw_text("ВИКТОРИНА", font_large, BLUE, SCREEN_WIDTH // 2, 150)

    # Кнопка Start
    start_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 300, 200, 60)
    mouse_pos = pygame.mouse.get_pos()
    hover = start_rect.collidepoint(mouse_pos)
    draw_button("Начать", font_medium, BLACK, start_rect, hover)

    # Обработка клика (будет вызвана из основного цикла)
    return start_rect


def game_screen():
    """Отрисовка экрана вопроса."""
    screen.fill(WHITE)
    q = questions[current_question]

    # Вопрос
    draw_text(q["question"], font_medium, BLACK, SCREEN_WIDTH // 2, 100)

    # Кнопки вариантов
    option_rects = []
    for i, opt in enumerate(q["options"]):
        rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, 200 + i * 80, 400, 60)
        option_rects.append(rect)
        mouse_pos = pygame.mouse.get_pos()
        hover = rect.collidepoint(mouse_pos)
        draw_button(opt, font_small, BLACK, rect, hover)

    # Информация о прогрессе
    draw_text(f"Вопрос {current_question + 1} из {len(questions)}", font_small, GRAY,
              SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)

    return option_rects


def result_screen():
    """Отрисовка экрана результата (после выбора ответа)."""
    screen.fill(WHITE)

    # Показываем сообщение о результате
    draw_text(show_result_message, font_medium, BLACK, SCREEN_WIDTH // 2, 200)

    # Кнопка Next
    next_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 400, 200, 60)
    mouse_pos = pygame.mouse.get_pos()
    hover = next_rect.collidepoint(mouse_pos)
    draw_button("Далее", font_medium, BLACK, next_rect, hover)

    return next_rect


def gameover_screen():
    """Отрисовка финального экрана."""
    screen.fill(WHITE)
    draw_text("ИГРА ОКОНЧЕНА", font_large, BLUE, SCREEN_WIDTH // 2, 150)
    draw_text(f"Ваш счёт: {score} из {len(questions)}", font_medium, BLACK,
              SCREEN_WIDTH // 2, 250)

    # Кнопки Play again и Exit
    again_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, 350, 180, 60)
    exit_rect = pygame.Rect(SCREEN_WIDTH // 2 + 20, 350, 180, 60)

    mouse_pos = pygame.mouse.get_pos()
    hover_again = again_rect.collidepoint(mouse_pos)
    hover_exit = exit_rect.collidepoint(mouse_pos)

    draw_button("Снова", font_medium, BLACK, again_rect, hover_again)
    draw_button("Выход", font_medium, BLACK, exit_rect, hover_exit)

    return again_rect, exit_rect


# Основной игровой цикл
clock = pygame.time.Clock()
running = True

while running:
    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Главное меню
            if game_state == MENU:
                start_rect = main_menu()  # получаем rect кнопки
                if start_rect.collidepoint(event.pos):
                    game_state = GAME
                    current_question = 0
                    score = 0
                    selected_option = -1
                    show_result_message = ""

            # Игровой экран
            elif game_state == GAME:
                option_rects = game_screen()
                for i, rect in enumerate(option_rects):
                    if rect.collidepoint(event.pos):
                        # Выбран ответ
                        selected_option = i
                        if i == questions[current_question]["correct"]:
                            score += 1
                            show_result_message = "Правильно!"
                        else:
                            correct_ans = questions[current_question]["options"][questions[current_question]["correct"]]
                            show_result_message = f"Неправильно! Правильный ответ: {correct_ans}"
                        game_state = RESULT
                        break

            # Экран результата
            elif game_state == RESULT:
                next_rect = result_screen()
                if next_rect.collidepoint(event.pos):
                    # Переход к следующему вопросу или финалу
                    if current_question + 1 < len(questions):
                        current_question += 1
                        game_state = GAME
                        selected_option = -1
                        show_result_message = ""
                    else:
                        game_state = GAMEOVER

            # Финальный экран
            elif game_state == GAMEOVER:
                again_rect, exit_rect = gameover_screen()
                if again_rect.collidepoint(event.pos):
                    game_state = MENU  # возврат в меню (можно сразу начать заново)
                elif exit_rect.collidepoint(event.pos):
                    running = False
                    pygame.quit()
                    sys.exit()

    # Отрисовка в зависимости от состояния
    if game_state == MENU:
        main_menu()
    elif game_state == GAME:
        game_screen()
    elif game_state == RESULT:
        result_screen()
    elif game_state == GAMEOVER:
        gameover_screen()

    pygame.display.flip()
    clock.tick(60)  # 60 FPS