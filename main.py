import pygame
import sys, os


if hasattr(sys, '_MEIPASS'):
    base_path = sys._MEIPASS
else:
    base_path = os.path.abspath(".")

def asset(path):
    return os.path.join(base_path, path)


pygame.init()
pygame.mixer.init()

# Window
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Adventure Game By Rawjet")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (40, 40, 40)
BLUE = (50, 150, 255)
LIGHT_BLUE = (80, 190, 255)

# Fonts
FONT = pygame.font.Font(None, 32)
BIGFONT = pygame.font.Font(None, 48)

# ------------------ LOAD IMAGE ------------------ #
bg_img = pygame.image.load(asset("assets/images/bg.png"))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

# ------------------ LOAD AUDIO ------------------ #
bg_music_path = asset("assets/music/bg.ogg")
gameover_sound = pygame.mixer.Sound(asset("assets/music/gameover.wav"))
win_sound = pygame.mixer.Sound(asset("assets/music/win.wav"))

story_text = "Enter your name:"
full_story_text = story_text
displayed_story_text = ""
char_index = 0
char_delay = 30
last_char_time = pygame.time.get_ticks()
typing_done = False

fade_alpha = 0
fade_speed = 10

STORY_BOX = pygame.Rect(40, 40, WIDTH - 80, 220)


def draw_text(text, x, y, color=WHITE):
    lines = text.split("\n")
    for i, line in enumerate(lines):
        t = FONT.render(line, True, color)
        screen.blit(t, (x, y + i * 30))


class Button:
    def __init__(self, x, y, w, h, text, callback):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.callback = callback

    def draw(self):
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse_pos)

        shadow = self.rect.move(3, 3)
        pygame.draw.rect(screen, BLACK, shadow, border_radius=10)

        color = LIGHT_BLUE if hovered else BLUE
        pygame.draw.rect(screen, color, self.rect, border_radius=10)

        text_surface = FONT.render(self.text, True, WHITE)
        text_shadow = FONT.render(self.text, True, BLACK)
        screen.blit(text_shadow, (self.rect.x + 12, self.rect.y + 12))
        screen.blit(text_surface, (self.rect.x + 10, self.rect.y + 10))

    def click(self, pos):
        if self.rect.collidepoint(pos):
            self.callback()

# Story Starts

name = ""
buttons = []
stage = "ask_name"

def reset_typing(text):
    global full_story_text, displayed_story_text, char_index, last_char_time, typing_done, story_text, fade_alpha
    full_story_text = text
    displayed_story_text = ""
    char_index = 0
    last_char_time = pygame.time.get_ticks()
    typing_done = False
    story_text = ""
    fade_alpha = 255

def next_stage(new_stage, text):
    global stage, buttons
    stage = new_stage
    buttons = []
    reset_typing(text)

def create_choice(a_text, a_action, b_text=None, b_action=None):
    global buttons
    buttons = []
    buttons.append(Button(80, 450, 300, 50, a_text, a_action))
    if b_text:
        buttons.append(Button(500, 450, 300, 50, b_text, b_action))


def after_ready():
    pygame.mixer.music.load(bg_music_path)
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.5)

    next_stage(
        "river_start",
        "You are exploring the Himalayas.\n"
        "You slip and fall into a fast-moving river!\n"
        "You see a floating log.\nWhat will you do?"
    )
    create_choice("Continue to swim (c)", choose_continue, "Climb (l)", choose_log)

def choose_continue():
    next_stage("continue_path", "You swim and spot a boat.\nWhat will you do?")
    create_choice("Swim (s)", swim_and_die, "Climb boat (c)", climb_boat)

def swim_and_die():
    pygame.mixer.music.fadeout(500)
    gameover_sound.play()
    next_stage("end", "You get tired and drown.\nGAME OVER.")

def climb_boat():
    next_stage("boat", "You climb the boat. It's empty.\nWill you start the boat or wait?")
    create_choice("Start boat (s)", start_boat, "Wait (w)", freeze_to_death)

def freeze_to_death():
    pygame.mixer.music.fadeout(500)
    gameover_sound.play()
    next_stage("end", "You wait... It gets cold.\nYou freeze.\nGAME OVER.")

def start_boat():
    next_stage(
        "fork",
        "You start the engine and ride downstream.\n"
        "The river splits.\nLeft: dark cave.\nRight: jungle."
    )
    create_choice("Left (l)", cave_win, "Right (r)", jungle_death)

def cave_win():
    pygame.mixer.music.fadeout(500)
    win_sound.play()
    next_stage("end", "You find carvings and shelter.\nYOU SURVIVE!\nYOU WIN!")

def jungle_death():
    pygame.mixer.music.fadeout(500)
    gameover_sound.play()
    next_stage("end", "Wild animals attack.\nGAME OVER.")

def choose_log():
    next_stage("log", "You climb the log but a snake bites you!\nStay on the log or swim to shore?")
    create_choice("Stay (c)", fisherman_save, "Swim to shore (h)", swim_shore)

def fisherman_save():
    next_stage(
        "fisherman",
        "A fisherman helps you.\nGo to his camp or rest by the river?"
    )
    create_choice("Go to camp (g)", camp_win, "Rest (r)", bear_attack)

def camp_win():
    pygame.mixer.music.fadeout(500)
    win_sound.play()
    next_stage("end", "You reach a warm camp.\nYOU SURVIVE!\nYOU WIN!")

def bear_attack():
    pygame.mixer.music.fadeout(500)
    gameover_sound.play()
    next_stage("end", "A bear attacks while resting.\nGAME OVER.")

def swim_shore():
    next_stage("shore", "You swim to shore but your leg is hurt.\nShout for help or crawl?")
    create_choice("Shout (s)", rescued_win, "Crawl (c)", forest_death)

def rescued_win():
    pygame.mixer.music.fadeout(500)
    win_sound.play()
    next_stage("end", "Rescuers hear you.\nYOU WIN!")

def forest_death():
    pygame.mixer.music.fadeout(500)
    gameover_sound.play()
    next_stage("end", "You get lost in the forest.\nGAME OVER.")

def restart_game():
    global name
    name = ""
    next_stage("ask_name", "Enter your name:")

# ********************MAIN********************

running = True

while running:
    clock.tick(60)
    screen.blit(bg_img, (0, 0))

    # Draw story box
    box_surface = pygame.Surface((STORY_BOX.width, STORY_BOX.height), pygame.SRCALPHA)
    box_surface.fill((0, 0, 0, 160))
    screen.blit(box_surface, STORY_BOX.topleft)

    # Typing effect
    now = pygame.time.get_ticks()
    if not typing_done and char_index < len(full_story_text):
        if now - last_char_time >= char_delay:
            displayed_story_text += full_story_text[char_index]
            char_index += 1
            last_char_time = now
            story_text = displayed_story_text
    elif char_index >= len(full_story_text):
        typing_done = True

    draw_text(story_text, STORY_BOX.x + 20, STORY_BOX.y + 20)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if not typing_done:
                displayed_story_text = full_story_text
                story_text = full_story_text
                char_index = len(full_story_text)
                typing_done = True
                continue
            for b in buttons:
                b.click(event.pos)

        if stage == "ask_name" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and name.strip():
                next_stage("ready", f"Welcome {name}!\nAre you ready?")
                create_choice("Yes (y)", after_ready, "No (n)", restart_game)
            elif event.key == pygame.K_BACKSPACE:
                name = name[:-1]
            elif len(event.unicode) == 1 and event.unicode.isprintable():
                name += event.unicode

    if stage == "ask_name":
        draw_text(name, STORY_BOX.x + 20, STORY_BOX.y + 120)

    # Draw buttons
    for b in buttons:
        b.draw()

    # Fade-in overlay
    if fade_alpha > 0:
        fade = pygame.Surface((WIDTH, HEIGHT))
        fade.fill((0, 0, 0))
        fade.set_alpha(fade_alpha)
        screen.blit(fade, (0, 0))
        fade_alpha -= fade_speed

    pygame.display.update()
