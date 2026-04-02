import pygame
import sys
import random
import copy

# Инициализация pygame
pygame.init()

# Настройки окна
WIDTH, HEIGHT = 400, 600  # Увеличили ширину для отображения следующей фигуры
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GHOST_COLOR = (100, 100, 100, 150)  # Полупрозрачный цвет для "призрачной" фигуры

# Шрифт



# Функция, которая будет вызываться при нажатии на кнопку
def button_action(count_points=0):
    columns = 11
    strings = 21
    screen_x = 250  # Ширина игрового поля
    screen_y = 500  # Высота игрового поля

    clock = pygame.time.Clock()

    cell_x = screen_x / (columns - 1)
    cell_y = screen_y / (strings - 1)
    fps = 60

    # Инициализация сетки
    grid = []
    for i in range(columns):
        grid.append([])
        for j in range(strings):
            grid[i].append([1, pygame.Rect(i * cell_x, j * cell_y, cell_x, cell_y), pygame.Color("Gray")])

    # Фигуры тетриса
    details = [
        [[-2, 0], [-1, 0], [0, 0], [1, 0]],  # линия
        [[-1, 1], [-1, 0], [0, 0], [1, 0]],  # L-образная
        [[1, 1], [-1, 0], [0, 0], [1, 0]],  # обратная L-образная
        [[-1, 1], [0, 1], [0, 0], [-1, 0]],  # квадрат
        [[1, 0], [1, 1], [0, 0], [-1, 0]],  # Z-образная
        [[0, 1], [-1, 0], [0, 0], [1, 0]],  # обратная Z-образная
        [[-1, 1], [0, 1], [0, 0], [1, 0]],  # T-образная
    ]

    # Создаём прямоугольники для каждой фигуры
    det = []
    for i in range(len(details)):
        det.append([])
        for j in range(4):
            det[i].append(pygame.Rect(
                details[i][j][0] * cell_x + cell_x * (columns // 2),
                details[i][j][1] * cell_y,
                cell_x,
                cell_y
            ))

    # Выбираем случайную фигуру
    det_choice = copy.deepcopy(random.choice(det))
    next_det = copy.deepcopy(random.choice(det))  # Следующая фигура

    # Создаем "призрачную" фигуру для отображения места падения
    ghost_det = copy.deepcopy(det_choice)

    count = 0
    game = True
    rotate = False
    speed_up = 0
    fl = 1

    front_text_count_points = pygame.font.Font("Pikesel-pgqda.otf", 35)
    font = pygame.font.Font("Pikesel-pgqda.otf", 40)

    while game and fl:
        delta_x = 0
        delta_y = 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    delta_x = -1
                elif event.key == pygame.K_RIGHT:
                    delta_x = 1
                elif event.key == pygame.K_UP:
                    rotate = True

        key = pygame.key.get_pressed()
        if key[pygame.K_DOWN]:
            count = 31 * fps

        # Очищаем экран
        screen.fill(pygame.Color(100, 115, 225, 100))

        # Рисуем сетку
        for i in range(columns - 1):
            for j in range(strings - 1):
                pygame.draw.rect(screen, grid[i][j][2], grid[i][j][1], grid[i][j][0])

        # Обновляем "призрачную" фигуру (место падения)
        ghost_det = copy.deepcopy(det_choice)
        ghost_fallen = False
        while not ghost_fallen:
            for i in range(4):
                ghost_det[i].y += cell_y
                if ((ghost_det[i].y >= screen_y) or
                        (grid[int(ghost_det[i].x // cell_x)][int(ghost_det[i].y // cell_y)][0] == 0)):
                    ghost_fallen = True
                    for i in range(4):
                        ghost_det[i].y -= cell_y

        # Рисуем "призрачную" фигуру
        for i in range(4):
            ghost_rect = ghost_det[i].copy()
            ghost_surface = pygame.Surface((ghost_rect.width, ghost_rect.height), pygame.SRCALPHA)
            pygame.draw.rect(ghost_surface, (0, 255, 0), ghost_surface.get_rect(), 2)
            screen.blit(ghost_surface, ghost_rect)

        # Рисуем текущую фигуру
        for i in range(4):
            pygame.draw.rect(screen, (0, 255, 0), det_choice[i])

        # Проверка границ
        of_side = 0
        for i in range(4):
            if det_choice[i].x < 0:
                of_side = 1
            elif det_choice[i].x >= screen_x:
                of_side = -1
        if of_side != 0:
            for i in range(4):
                det_choice[i].x += (cell_x * of_side)

        # Проверка столкновений
        for i in range(4):
            if ((det_choice[i].x + delta_x * cell_x < 0) or (det_choice[i].x + delta_x * cell_x >= screen_x)):
                delta_x = 0
            if ((det_choice[i].y + cell_y >= screen_y) or (
                    grid[int(det_choice[i].x // cell_x)][int(det_choice[i].y // cell_y) + 1][0] == 0)):
                delta_y = 0
                for i in range(4):
                    x = int(det_choice[i].x // cell_x)
                    y = int(det_choice[i].y // cell_y)
                    grid[x][y][0] = 0
                    grid[x][y][2] = pygame.Color("Gray")

                t = 0
                for p in range(columns):
                    t += grid[p][0][0]
                if t != 11:
                    fl = 0
                #speed_up += 1
                det_choice = copy.deepcopy(next_det)
                next_det = copy.deepcopy(random.choice(det))  # Генерируем новую следующую фигуру
                ghost_det = copy.deepcopy(det_choice)  # Обновляем "призрачную" фигуру

        # Движение фигуры
        for i in range(4):
            det_choice[i].x += delta_x * cell_x

        count += fps
        if count > 30 * fps - speed_up * 20:
            for i in range(4):
                det_choice[i].y += delta_y * cell_y
            count = 0

        # Поворот фигуры
        if rotate:
            C = det_choice[2]
            for i in range(4):
                x = det_choice[i].y - C.y
                y = det_choice[i].x - C.x
                det_choice[i].x = C.x - x
                det_choice[i].y = C.y + y
            rotate = False

        # Отрисовка информации справа
        right_panel_x = screen_x + 40

        # Рисуем следующую фигуру
        next_text = font.render("NEXT: ", True, WHITE)
        screen.blit(next_text, (right_panel_x, 50))

        # Центрируем следующую фигуру в правой панели
        min_x = min(rect.x for rect in next_det)
        max_x = max(rect.x for rect in next_det)
        center_x = right_panel_x + (WIDTH - right_panel_x) // 2 - (max_x - min_x + cell_x) // 2

        for i in range(4):
            next_rect = next_det[i].copy()
            next_rect.x = center_x + (next_det[i].x - min_x)
            next_rect.y = 100 + next_det[i].y
            pygame.draw.rect(screen, (0, 255, 0), next_rect)

        # Очки
        text1 = front_text_count_points.render(f"POINTS: {str(count_points)}", 1, (255, 255, 255))
        screen.blit(text1, (20, 530))

        # Проверка заполненных строк
        for j in range(strings - 1, -1, -1):
            count_cells = 0
            for i in range(columns):
                if grid[i][j][0] == 0:
                    count_cells += 1
                else:
                    break
            if count_cells == (columns - 1):
                for l in range(columns):
                    grid[l][0][0] = 1
                for k in range(j, -1, -1):
                    for l in range(columns):
                        grid[l][k][0] = grid[l][k - 1][0]
                count_points += 1
                speed_up += 1

        pygame.display.flip()
        clock.tick(fps)
    return count_points


class Button:
    def __init__(self, x, y, width, height, text, action, count_points=0, radius=10):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.radius = radius
        self.count_points = count_points
        self.is_hovered = False

    def draw_rounded_rect(self, surface, color, rect, radius, border_color=None, border_width=0):
        """Рисует прямоугольник с закруглёнными углами с возможной обводкой"""
        pygame.draw.rect(surface, color, rect, border_radius=radius)
        if border_color and border_width > 0:
            pygame.draw.rect(surface, border_color, rect, border_width, border_radius=radius)

    def draw(self, surface):
        # Цвет кнопки с эффектом наведения
        base_color = (100, 115, 225)  # Основной цвет
        hover_color = (130, 145, 255)  # Цвет при наведении
        border_color = BLACK  # Цвет обводки
        border_width = 4  # Толщина обводки

        # Выбираем цвет в зависимости от наведения
        color = hover_color if self.is_hovered else base_color

        # Рисуем кнопку с обводкой
        self.draw_rounded_rect(surface, color, self.rect, self.radius, border_color, border_width)

        # Текст кнопки
        front_text_START = pygame.font.Font("Pikesel-pgqda.otf", 35)
        text_surf = front_text_START.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

        # Текст с рекордом
        text_rect2 = pygame.Rect(text_rect[0] - 50, text_rect[1] + 155, text_rect[2], text_rect[3])
        front_text_count_points = pygame.font.Font("Pikesel-pgqda.otf", 40)
        text1 = front_text_count_points.render(f"Max record: {str(self.count_points)}", 1, BLACK)
        surface.blit(text1, text_rect2)

        width = self.rect[2] * 2
        size_image = 270
        image = pygame.image.load('LOGO2.jpg').convert()
        new_image = pygame.transform.scale(image, (size_image, size_image))
        surface.blit(new_image, (width // 2 - size_image // 2, 0))

    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.count_points = max(self.action(), self.count_points)
                timer_duration = 3000
                start_time = pygame.time.get_ticks()
                fl = 1
                while fl:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            quit()

                    current_time = pygame.time.get_ticks()
                    if current_time - start_time >= timer_duration:
                        fl = 0

                    screen.fill(WHITE)

                    width = self.rect[2] * 2
                    front_text_count_points = pygame.font.Font("Pikesel-pgqda.otf", 60)
                    text1 = front_text_count_points.render("TRY AGAIN...", 1, BLACK)
                    screen.blit(text1, (width // 2 - 130, 200))


                    size_image = 240
                    image = pygame.image.load('pic.jpg').convert()
                    new_image = pygame.transform.scale(image, (size_image, size_image))
                    screen.blit(new_image, (width // 2 - size_image // 2, 250))

                    pygame.display.flip()

                    pygame.time.wait(10)


button = Button(WIDTH // 2 - 100, HEIGHT // 2 - 25, 200, 50, "START", button_action)


# Основной цикл
def main():
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            button.handle_event(event)

        # Проверка наведения мыши
        mouse_pos = pygame.mouse.get_pos()
        button.check_hover(mouse_pos)

        # Отрисовка
        screen.fill(WHITE)
        button.draw(screen)

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
