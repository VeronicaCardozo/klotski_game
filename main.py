# ─── Klotski Puzzle -
import pygame
import sys
import time

# ─── Inicia
pygame.init()
WIDTH, HEIGHT = 400, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Klotski Puzzle")
clock = pygame.time.Clock()

# ─── Colores y Fuente
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (100, 149, 237)
WHITE = (255, 255, 255)
font = pygame.font.SysFont(None, 36)

# ─── Recursos
bloque_rojo_img = pygame.image.load("assets/bloque_rojo.png")
bloque_verde_v_img = pygame.image.load("assets/bloque_verde_v.png")
bloque_verde_s_img = pygame.image.load("assets/bloque_verde_s.png")
sound_move = pygame.mixer.Sound("assets/move.wav")
start_time = time.time()

# ─── Configuración del tablero
CELL_SIZE = 100
pieces = [
    {"image": bloque_rojo_img, "rect": pygame.Rect(100, 0, 200, 200)},
    {"image": bloque_verde_v_img, "rect": pygame.Rect(0, 0, 100, 200)},
    {"image": bloque_verde_v_img, "rect": pygame.Rect(300, 0, 100, 200)},
    {"image": bloque_verde_v_img, "rect": pygame.Rect(0, 200, 100, 200)},
    {"image": bloque_verde_v_img, "rect": pygame.Rect(300, 200, 100, 200)},
    {"image": bloque_verde_s_img, "rect": pygame.Rect(100, 200, 100, 100)},
    {"image": bloque_verde_s_img, "rect": pygame.Rect(200, 200, 100, 100)},
    {"image": bloque_verde_s_img, "rect": pygame.Rect(100, 300, 100, 100)},
    {"image": bloque_verde_s_img, "rect": pygame.Rect(200, 300, 100, 100)}
]


def can_move(piece, new_x, new_y):
    temp = piece["rect"].copy()
    temp.topleft = (new_x, new_y)
    if temp.left < 0 or temp.right > WIDTH or temp.top < 0 or temp.bottom > HEIGHT:
        return False
    for other in pieces:
        if other != piece and temp.colliderect(other["rect"]):
            return False
    return True


def move_piece(piece, dx, dy):
    new_x = piece["rect"].x + dx
    new_y = piece["rect"].y + dy
    if can_move(piece, new_x, new_y):
        piece["rect"].x = new_x
        piece["rect"].y = new_y
        sound_move.play()


# ─── Bucle Principal
running = True
selected_piece = None

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            for piece in pieces:
                if piece["rect"].collidepoint(event.pos):
                    selected_piece = piece
                    start_drag = event.pos

        elif event.type == pygame.MOUSEBUTTONUP and selected_piece:
            end_drag = event.pos
            dx = end_drag[0] - start_drag[0]
            dy = end_drag[1] - start_drag[1]

            if abs(dx) > abs(dy):
                dx = CELL_SIZE if dx > 0 else -CELL_SIZE
                dy = 0
            else:
                dy = CELL_SIZE if dy > 0 else -CELL_SIZE
                dx = 0

            move_piece(selected_piece, dx, dy)
            selected_piece = None

    # ─ Dibujar pantalla ─
    WINDOW.fill(BLUE)
    for piece in pieces:
        WINDOW.blit(piece["image"], piece["rect"])

    # ─ Cronómetro ─
    elapsed = int(time.time() - start_time)
    timer = font.render(f"Tiempo: {elapsed}s", True, WHITE)
    WINDOW.blit(timer, (10, 460))

    # ─ Victoria ─
    for piece in pieces:
        if piece["image"] == bloque_rojo_img and piece["rect"].topleft == (100, 300):
            msg = font.render("¡GANASTE!", True, WHITE)
            WINDOW.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2))
            pygame.display.update()
            pygame.time.delay(3000)
            running = False

    pygame.display.update()

pygame.quit()
sys.exit()
