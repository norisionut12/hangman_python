# Hangman (Spânzurătoarea), made with pygame.
# The player guesses a random word by clicking letters on an on-screen keyboard.
# Each wrong letter draws one more part of the man; after 7 mistakes the round is lost.
#
# The names in the code are in Romanian:
#   cuvant = word, litere_ghicite = guessed letters, greseli = mistakes, scor = score,
#   butoane = buttons, litera = letter, deseneaza_omul = draw the man, jocul = the game

import pygame
import random
import math

# Window: start pygame and open an 800 x 620 window
pygame.init()
WIDTH, HEIGHT = 800, 620
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spânzurătoarea")

# Colors (RGB): white, black, green, red, blue
ALB = (255, 255, 255)
NEGRU = (0, 0, 0)
VERDE = (0, 200, 0)
ROSU = (200, 0, 0)
ALBASTRU = (0, 0, 200)

# Fonts: large for the word and the messages, small for the score and the letters
FONT_MARE = pygame.font.SysFont('arial', 40)
FONT_MIC = pygame.font.SysFont('arial', 24)

# Words the game can choose from; RAZA = button radius, SPATIU = gap between buttons
LISTA_CUVINTE = ["python", "scoala", "calculator", "internet", "masina", "dinozaur", "laptop"]
RAZA = 20
SPATIU = 15

# Draws the gallows, then one more body part for each mistake
def deseneaza_omul(greseli):
    # Gallows (always visible): base, pole, beam and rope
    x = 150
    y = 500
    pygame.draw.line(SCREEN, NEGRU, (x -50, y), (x + 50, y), 5)
    pygame.draw.line(SCREEN, NEGRU, (x, y), (x, 100), 5)
    pygame.draw.line(SCREEN, NEGRU, (x, 100), (x + 100, 100), 5)
    pygame.draw.line(SCREEN, NEGRU, (x + 100, 100), (x + 100, 130), 5)
    # Mistakes 1 to 6, in order: head, body, left arm, right arm, left leg, right leg
    if greseli >= 1:
        pygame.draw.circle(SCREEN, NEGRU, (250, 150), 20, 5)
    if greseli >= 2:
        pygame.draw.line(SCREEN, NEGRU, (250, 170), (250, 250), 5)
    if greseli >= 3:
        pygame.draw.line(SCREEN, NEGRU, (250, 190), (210, 210), 5)
    if greseli >= 4:
        pygame.draw.line(SCREEN, NEGRU, (250, 190), (290, 210), 5)
    if greseli >= 5:
        pygame.draw.line(SCREEN, NEGRU, (250, 250), (220, 300), 5)
    if greseli >= 6:
        pygame.draw.line(SCREEN, NEGRU, (250, 250), (280, 300), 5)
    # Mistake 7: the face (eyes and a sad mouth), the man is complete
    if greseli >= 7:
        pygame.draw.circle(SCREEN, NEGRU, (245, 150), 2)
        pygame.draw.circle(SCREEN, NEGRU, (255, 150), 2)
        pygame.draw.arc(SCREEN, NEGRU, (242, 154, 16, 10), 0, 3.14, 2)

# The game: setup, then the main loop (events -> game logic -> drawing)
def jocul():
    # State of the round: random word, guessed letters, mistakes, score, end flags
    running = True
    clock = pygame.time.Clock()
    cuvant = random.choice(LISTA_CUVINTE)
    litere_ghicite = []
    greseli = 0
    scor = 0
    game_over = False
    am_castigat = False
    # On-screen keyboard: 26 round buttons in QWERTY order, on 3 rows (10, 9 and 7 letters)
    butoane = []
    alfabet = [
        "q","w","e","r","t","y","u","i","o","p",
        "a","s","d","f","g","h","j","k","l",
        "z","x","c","v","b","n","m"
    ]
    start_x = 220
    start_y = 460
    rand1 = 10
    rand2 = 9
    rand3 = 7

    # Position of each button; rows 2 and 3 are shifted to the right, like on a real keyboard.
    # Each button is a list: [x, y, letter, pressed, color]
    for i in range(len(alfabet)):
        litera = alfabet[i]
        if i < rand1:
            posX = start_x + i * (RAZA * 2 + SPATIU)
            posY = start_y
        elif i < rand1 + rand2:
            posX = start_x + (i - rand1) * (RAZA * 2 + SPATIU) + (RAZA + SPATIU) // 2
            posY = start_y + RAZA * 2 + SPATIU
        else:
            posX = start_x + (i - rand1 - rand2) * (RAZA * 2 + SPATIU) + (RAZA + SPATIU)
            posY = start_y + 2 * (RAZA * 2 + SPATIU)
        butoane.append([posX, posY, litera, False, NEGRU])

    # Main loop, 60 frames per second, until the window is closed
    while running:
        clock.tick(60)
        # 1. Events: closing the window, keys R and H, mouse clicks
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                # R (at any time): new word, score, mistakes and buttons are reset
                if event.key == pygame.K_r:
                    cuvant = random.choice(LISTA_CUVINTE)
                    litere_ghicite = []
                    greseli = 0
                    scor = 0
                    game_over = False
                    am_castigat = False
                    for k in range(len(butoane)):
                        butoane[k][3] = False
                        butoane[k][4] = NEGRU
                # H: hint, reveals a random hidden letter of the word, costs 40 points
                if event.key == pygame.K_h and game_over == False:
                    litere_necunoscute = []
                    for caracter in cuvant:
                        if caracter not in litere_ghicite:
                            litere_necunoscute.append(caracter)
                    if len(litere_necunoscute) > 0:
                        litera_aleasa = random.choice(litere_necunoscute)
                        litere_ghicite.append(litera_aleasa)
                        scor -= 40
                        for k in range(len(butoane)):
                            if butoane[k][2] == litera_aleasa:
                                butoane[k][3] = True
                                butoane[k][4] = VERDE
            # Mouse click: a button is hit if the click is inside its circle (distance < RAZA).
            # Correct letter -> green, +20 points; wrong -> red, one more mistake, -10 points
            if event.type == pygame.MOUSEBUTTONDOWN and game_over == False:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                for i in range(len(butoane)):
                    bx = butoane[i][0]
                    by = butoane[i][1]
                    blitera = butoane[i][2]
                    b_apasat = butoane[i][3]
                    distanta = math.sqrt((bx - mouse_x) ** 2 + (by - mouse_y) ** 2)
                    if distanta < RAZA and b_apasat == False:
                        butoane[i][3] = True
                        if blitera in cuvant:
                            litere_ghicite.append(blitera)
                            butoane[i][4] = VERDE
                            scor += 20
                        else:
                            greseli += 1
                            butoane[i][4] = ROSU
                            scor -= 10

        # 2. Check the end of the round:
        #    7 mistakes -> lost; every letter of the word guessed -> won, +100 points
        if game_over == False:
            if greseli >= 7:
                game_over = True
                am_castigat = False
            litere_bune = 0
            for litera_cuvant in cuvant:
                if litera_cuvant in litere_ghicite:
                    litere_bune += 1
            if litere_bune == len(cuvant):
                game_over = True
                am_castigat = True
                scor += 100

        # 3. Drawing: white background, gallows and man, score, hint text
        SCREEN.fill(ALB)
        deseneaza_omul(greseli)
        text_scor = FONT_MIC.render("Scor: " + str(scor), True, NEGRU)
        SCREEN.blit(text_scor, (10, 10))
        text_hint = FONT_MIC.render("Apasa H pentru indiciu (-40p)", True, ALBASTRU)
        SCREEN.blit(text_hint, (400, 10))

        # The word: guessed letters are shown, the others appear as "_"
        cuvant_afisat = ""
        for litera in cuvant:
            if litera in litere_ghicite:
                cuvant_afisat += litera + " "
            else:
                cuvant_afisat += "_ "
        cuv_de_ghicit = FONT_MARE.render(cuvant_afisat.upper(), True, NEGRU)
        SCREEN.blit(cuv_de_ghicit, (300, 350))

        # Letter buttons, in their current color (black, green or red)
        for i in range(len(butoane)):
            x = butoane[i][0]
            y = butoane[i][1]
            caracter = butoane[i][2]
            culoare = butoane[i][4]
            pygame.draw.circle(SCREEN, culoare, (x, y), RAZA, 2)
            litera_img = FONT_MIC.render(caracter.upper(), True, culoare)
            SCREEN.blit(litera_img, (x - 10, y - 15))

        # End message: won / lost (with the hidden word), and how to restart
        if game_over:
            if am_castigat:
                mesaj = FONT_MARE.render("AI CASTIGAT! :)", True, VERDE)
                SCREEN.blit(mesaj, (280, 200))
            else:
                mesaj = FONT_MARE.render("AI PIERDUT! :(", True, ROSU)
                cuvant_final = FONT_MIC.render("Cuvantul era: " + cuvant, True, NEGRU)
                SCREEN.blit(mesaj, (280, 200))
                SCREEN.blit(cuvant_final, (280, 250))
            restart_msg = FONT_MIC.render("Apasa tasta R pentru restart", True, ALBASTRU)
            SCREEN.blit(restart_msg, (250, 300))

        # Show the new frame on the screen
        pygame.display.flip()

    # The window was closed: stop pygame
    pygame.quit()

# Start the game
jocul()