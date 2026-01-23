import pygame

# Inicializar Pygame
pygame.init()

# Configurar pantalla
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mario con Suelo")

# Cargar imagen de Mario
mario_img = pygame.image.load("mario.png")
mario_img = pygame.transform.scale(mario_img, (237, 177.5))  # Cambia el tamaño (ancho, alto)

# Definir variables de Mario
mario_x = 100
mario_y = 320  # Lo posicionamos sobre el suelo
vel_x = 5  # Velocidad de movimiento lateral
vel_y = 0  # Velocidad vertical
gravedad = 1  # Simulación de gravedad
salto = -15  # Fuerza del salto
en_suelo = True  # Verifica si Mario está tocando el suelo

# Definir el suelo
suelo_y = 320  # Posición Y del suelo (altura)
suelo_rect = pygame.Rect(0, suelo_y, WIDTH, HEIGHT - suelo_y)

# Bucle principal del juego
running = True
while running:
    screen.fill((135, 206, 250))  # Color de fondo (azul cielo)

    # Manejo de eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Detectar salto con ESPACIO
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and en_suelo:
                vel_y = salto  # Aplica velocidad hacia arriba
                en_suelo = False  # Ya no está en el suelo


# # JLY - Lógica de gravedad y caída
    vel_y += gravedad  # Aumenta la velocidad de caída
    mario_y += vel_y  # Actualiza la posición en Y

    # Evitar que Mario atraviese el suelo
    if mario_y > suelo_y - 120:
        mario_y = suelo_y - 120
        en_suelo = True
        vel_y = 0  # Detener la velocidad de caída

    # Dibujar suelo
    pygame.draw.rect(screen, (139, 69, 19), suelo_rect)  # Color marrón
    # Dibujar a Mario en pantalla
    screen.blit(mario_img, (mario_x, mario_y))

    # Actualizar pantalla
    pygame.display.update()

    # Control de FPS
    pygame.time.delay(30)

# Salir de pygame
pygame.quit()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def fake_hacking():
    clear()
    print("INICIANDO CONEXIÓN CON SERVIDOR SECRETO...")
    time.sleep(2)
    for i in range(10):
        print(f"[+] Accediendo al puerto {random.randint(1000,9999)}...")
        time.sleep(0.2)
    print("[+] Conexión establecida.")
    time.sleep(1)
    
    print("\n[+] Iniciando transferencia de datos encriptados...")
    for i in range(20):
        data = ''.join(random.choices('ABCDEF0123456789', k=32))
        print(f"[DATA] {data}")
        time.sleep(0.1)
    
    print("\n[+] DESCIFRANDO ARCHIVOS...")
    for i in range(5):
        print(f"[*] Progreso: {i*20}%")
        time.sleep(0.5)
    print("[*] Progreso: 100%")
    time.sleep(1)

    print("\n[+] ACCESO A SISTEMA COMPLETO. ARCHIVOS OBTENIDOS.")
    print("[!] DESCONECTANDO Y ELIMINANDO RASTROS...")
    time.sleep(2)
    print("[+] RASTROS ELIMINADOS. OPERACIÓN EXITOSA.")

fake_hacking()