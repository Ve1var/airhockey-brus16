from brus16 import *
import math

from tools.brus16_cfg import KEY_DOWN, KEY_LEFT, KEY_MEM, KEY_RIGHT, KEY_UP, RECT_COLOR, RECT_H, RECT_MEM, RECT_SIZE, RECT_W, RECT_X, RECT_Y, SCREEN_H, SCREEN_W
from tools.brus16_lib import rgb, save_game
from tools.svgbits import rect

# ============ Layout ============
FW = 600
FH = 350
WT = 6
FMX = 20
FMY = (SCREEN_H - FH) // 2

FX_MIN = FMX + WT
FX_MAX = FMX + FW - WT
FY_MIN = FMY + WT
FY_MAX = FMY + FH - WT

GOAL_H = 120
GOAL_Y1 = (SCREEN_H - GOAL_H) // 2
GOAL_Y2 = GOAL_Y1 + GOAL_H

PADDLE_SIZE = 40
PADDLE_HALF = 20
PADDLE_SPEED = 5

PLAYER_X_MIN = FX_MIN
PLAYER_X_MAX = SCREEN_W // 2 - PADDLE_SIZE - 5
PLAYER_Y_MIN = FY_MIN
PLAYER_Y_MAX = FY_MAX - PADDLE_SIZE

AI_X_MIN = SCREEN_W // 2 + 5
AI_X_MAX = FX_MAX - PADDLE_SIZE
AI_Y_MIN = FY_MIN
AI_Y_MAX = FY_MAX - PADDLE_SIZE
AI_HOME_X = AI_X_MAX - 30
AI_SPEED = 4
AI_REACTION_DELAY = 8

PUCK_SIZE = 18
PUCK_HALF = 9
PUCK_MAX_SPEED = 6
PUCK_MIN_SPEED = 2
PUCK_START_X = SCREEN_W // 2 - PUCK_HALF
PUCK_START_Y = SCREEN_H // 2 - PUCK_HALF

WIN_SCORE = 7
RESET_DELAY = 30

# ============ Angle table ============
ANGLE_VX = []
ANGLE_VY = []
for angle in range(25, 80, 10):
    a = math.radians(angle)
    ANGLE_VX.append(round(4 * math.cos(a)))
    ANGLE_VY.append(round(4 * math.sin(a)))
ANGLE_COUNT = len(ANGLE_VX)
RNG_SEED = 20077

# ============ Goal animation ============
GOAL_ANIM_FRAMES = 64
GOAL_ANIM_HEIGHT = 70
ARC = []
for t in range(GOAL_ANIM_FRAMES + 1):
    v = GOAL_ANIM_HEIGHT * 4 * t * (GOAL_ANIM_FRAMES - t) // (GOAL_ANIM_FRAMES * GOAL_ANIM_FRAMES)
    ARC.append(v)

# Победный баннер
BANNER_SIZE = 40
BANNER_X = SCREEN_W // 2 - BANNER_SIZE // 2
BANNER_Y = 8
BANNER_DURATION = 120
BANNER_FLASH_PERIOD = 10
BANNER_FLASH_COUNT = 6

# Летун 30 → 10
FLYER_SIZE_START = PUCK_SIZE
FLYER_SIZE_END = 10
FLYER_SIZE_DELTA = FLYER_SIZE_START - FLYER_SIZE_END   # 20

FLYER_CX_LEFT = FX_MIN + PUCK_HALF    # 35
FLYER_CX_RIGHT = FX_MAX - PUCK_HALF   # 605
FLYER_CY = SCREEN_H // 2              # 240

PIP_SIZE = 10
PIP_HALF = PIP_SIZE // 2              # 5
PIP_GAP = 6
PIP_Y = 8

# E2 — мигание пипса
PIP_FLASH_PERIOD = 6
PIP_FLASH_COUNT = 3

# ============ Colors ============
COL_WALL = rgb(0x7080a0)
COL_GOAL = rgb(0x40ff80)
COL_PLAYER = rgb(0x4080ff)
COL_AI = rgb(0xff4040)
COL_PUCK = rgb(0xffffff)
COL_OFF = rgb(0x202028)
COL_CENTER = rgb(0x505070)

# ============ Rects ============
TOP_WALL = [1, FMX, FMY, FW, WT, COL_WALL]
BOT_WALL = [1, FMX, FMY + FH - WT, FW, WT, COL_WALL]
LEFT_WALL_T = [1, FMX, FMY + WT, WT, GOAL_Y1 - FMY - WT, COL_WALL]
LEFT_WALL_B = [1, FMX, GOAL_Y2, WT, FMY + FH - WT - GOAL_Y2, COL_WALL]
RIGHT_WALL_T = [1, FMX + FW - WT, FMY + WT, WT, GOAL_Y1 - FMY - WT, COL_WALL]
RIGHT_WALL_B = [1, FMX + FW - WT, GOAL_Y2, WT, FMY + FH - WT - GOAL_Y2, COL_WALL]
LEFT_GOAL = [1, FMX, GOAL_Y1, WT, GOAL_H, COL_GOAL]
RIGHT_GOAL = [1, FMX + FW - WT, GOAL_Y1, WT, GOAL_H, COL_GOAL]
CENTER_LINE = [1, SCREEN_W // 2 - 1, FY_MIN, 2, FH - 2 * WT, COL_CENTER]

PLAYER_PAD = [1, 100, (SCREEN_H - PADDLE_SIZE) // 2, PADDLE_SIZE, PADDLE_SIZE, COL_PLAYER]
AI_PAD = [1, AI_HOME_X, (SCREEN_H - PADDLE_SIZE) // 2, PADDLE_SIZE, PADDLE_SIZE, COL_AI]
PUCK = [1, PUCK_START_X, PUCK_START_Y, PUCK_SIZE, PUCK_SIZE, COL_PUCK]

PLAYER_PIPS = []
for i in range(WIN_SCORE):
    PLAYER_PIPS += [1, 20 + i * (PIP_SIZE + PIP_GAP), PIP_Y, PIP_SIZE, PIP_SIZE, COL_OFF]
AI_PIPS = []
for i in range(WIN_SCORE):
    x0 = SCREEN_W - 20 - WIN_SCORE * (PIP_SIZE + PIP_GAP) + PIP_GAP
    AI_PIPS += [1, x0 + i * (PIP_SIZE + PIP_GAP), PIP_Y, PIP_SIZE, PIP_SIZE, COL_OFF]

GOAL_FLYER = [1, -100, -100, FLYER_SIZE_START, FLYER_SIZE_START, 0]
WINNER_BANNER = [1, -100, -100, BANNER_SIZE, BANNER_SIZE, 0]

# ============ IDs ============
def next_id(id, data):
    return id + len(data) // RECT_SIZE

TOP_WALL_ID = next_id(0, [])
BOT_WALL_ID = next_id(TOP_WALL_ID, TOP_WALL)
LEFT_WALL_T_ID = next_id(BOT_WALL_ID, BOT_WALL)
LEFT_WALL_B_ID = next_id(LEFT_WALL_T_ID, LEFT_WALL_T)
RIGHT_WALL_T_ID = next_id(LEFT_WALL_B_ID, LEFT_WALL_B)
RIGHT_WALL_B_ID = next_id(RIGHT_WALL_T_ID, RIGHT_WALL_T)
LEFT_GOAL_ID = next_id(RIGHT_WALL_B_ID, RIGHT_WALL_B)
RIGHT_GOAL_ID = next_id(LEFT_GOAL_ID, LEFT_GOAL)
CENTER_LINE_ID = next_id(RIGHT_GOAL_ID, RIGHT_GOAL)
PLAYER_PAD_ID = next_id(CENTER_LINE_ID, CENTER_LINE)
AI_PAD_ID = next_id(PLAYER_PAD_ID, PLAYER_PAD)
PUCK_ID = next_id(AI_PAD_ID, AI_PAD)
PLAYER_PIPS_ID = next_id(PUCK_ID, PUCK)
AI_PIPS_ID = next_id(PLAYER_PIPS_ID, PLAYER_PIPS)
GOAL_FLYER_ID = next_id(AI_PIPS_ID, AI_PIPS)
WINNER_BANNER_ID = next_id(GOAL_FLYER_ID, GOAL_FLYER)

RECTANGLES_ALL = (TOP_WALL + BOT_WALL + LEFT_WALL_T + LEFT_WALL_B +
                  RIGHT_WALL_T + RIGHT_WALL_B + LEFT_GOAL + RIGHT_GOAL +
                  CENTER_LINE + PLAYER_PAD + AI_PAD + PUCK +
                  PLAYER_PIPS + AI_PIPS + GOAL_FLYER + WINNER_BANNER)

main = f'''
def main():
    setup()
    while true:
        if goal_anim >= 0:
            animate_goal()
        elif pip_flash >= 0:
            animate_pip_flash()
        elif winner_banner >= 0:
            animate_winner()
        elif finished:
            finished_timer -= 1
            if finished_timer <= 0:
                end_game()
        else:
            update()
        wait()

def setup():
    copy(rect_all, {RECT_MEM}, {len(RECTANGLES_ALL)})
    reset_puck(-1)

def update():
    read_input()
    move_player()
    move_ai()
    move_puck()

def end_game():
    player_score = 0
    ai_score = 0
    finished = 0
    finished_timer = 0
    ai_timer = 0
    goal_anim = -1
    pip_flash = -1
    winner_banner = -1
    winner_banner_side = -1
    banner_flash_count = 0
    banner_flash_timer = 0
    poke({rect[GOAL_FLYER_ID].addr + RECT_X}, -100)
    poke({rect[WINNER_BANNER_ID].addr + RECT_X}, -100)
    update_pips()
    reset_puck(-1)

def read_input():
    player_vx = 0
    player_vy = 0
    if peek({KEY_MEM + KEY_LEFT}):
        player_vx = -{PADDLE_SPEED}
    if peek({KEY_MEM + KEY_RIGHT}):
        player_vx = {PADDLE_SPEED}
    if peek({KEY_MEM + KEY_UP}):
        player_vy = -{PADDLE_SPEED}
    if peek({KEY_MEM + KEY_DOWN}):
        player_vy = {PADDLE_SPEED}

def move_player():
    addr = rect_addr({PLAYER_PAD_ID})
    px = peek(addr + {RECT_X}) + player_vx
    py = peek(addr + {RECT_Y}) + player_vy
    if px < {PLAYER_X_MIN}: px = {PLAYER_X_MIN}
    if px > {PLAYER_X_MAX}: px = {PLAYER_X_MAX}
    if py < {PLAYER_Y_MIN}: py = {PLAYER_Y_MIN}
    if py > {PLAYER_Y_MAX}: py = {PLAYER_Y_MAX}
    poke(addr + {RECT_X}, px)
    poke(addr + {RECT_Y}, py)

def move_ai():
    ai_timer -= 1
    if ai_timer <= 0:
        ai_timer = {AI_REACTION_DELAY}
        puck_addr = rect_addr({PUCK_ID})
        bx = peek(puck_addr + {RECT_X})
        by = peek(puck_addr + {RECT_Y})
        tx = {AI_HOME_X}
        ty = by + {PUCK_HALF} - {PADDLE_HALF}
        if bx > {SCREEN_W // 2}:
            tx = bx + {PUCK_HALF} - {PADDLE_HALF}
        if tx < {AI_X_MIN}: tx = {AI_X_MIN}
        if tx > {AI_X_MAX}: tx = {AI_X_MAX}
        if ty < {AI_Y_MIN}: ty = {AI_Y_MIN}
        if ty > {AI_Y_MAX}: ty = {AI_Y_MAX}
        ai_target_x = tx
        ai_target_y = ty
    addr = rect_addr({AI_PAD_ID})
    px = peek(addr + {RECT_X})
    py = peek(addr + {RECT_Y})
    vx = 0
    vy = 0
    if ai_target_x > px + 2: vx = {AI_SPEED}
    elif ai_target_x < px - 2: vx = -{AI_SPEED}
    if ai_target_y > py + 2: vy = {AI_SPEED}
    elif ai_target_y < py - 2: vy = -{AI_SPEED}
    px += vx
    py += vy
    if px < {AI_X_MIN}: px = {AI_X_MIN}
    if px > {AI_X_MAX}: px = {AI_X_MAX}
    if py < {AI_Y_MIN}: py = {AI_Y_MIN}
    if py > {AI_Y_MAX}: py = {AI_Y_MAX}
    poke(addr + {RECT_X}, px)
    poke(addr + {RECT_Y}, py)
    ai_vx = vx
    ai_vy = vy

def move_puck():
    col_x = peek({rect[PUCK_ID].x}) + puck_vx
    col_y = peek({rect[PUCK_ID].y}) + puck_vy
    col_vx = puck_vx
    col_vy = puck_vy
    if col_y < {FY_MIN}:
        col_y = {FY_MIN}
        col_vy = -col_vy
    elif col_y > {FY_MAX - PUCK_SIZE}:
        col_y = {FY_MAX - PUCK_SIZE}
        col_vy = -col_vy
    cy = col_y + {PUCK_HALF}
    if col_x < {FX_MIN}:
        if (cy > {GOAL_Y1}) & (cy < {GOAL_Y2}):
            ai_score += 1
            start_goal_anim(1)
            return
        col_x = {FX_MIN}
        col_vx = -col_vx
    elif col_x > {FX_MAX - PUCK_SIZE}:
        if (cy > {GOAL_Y1}) & (cy < {GOAL_Y2}):
            player_score += 1
            start_goal_anim(0)
            return
        col_x = {FX_MAX - PUCK_SIZE}
        col_vx = -col_vx
    collide({PLAYER_PAD_ID}, player_vx, player_vy)
    collide({AI_PAD_ID}, ai_vx, ai_vy)
    if col_vx > {PUCK_MAX_SPEED}: col_vx = {PUCK_MAX_SPEED}
    if col_vx < -{PUCK_MAX_SPEED}: col_vx = -{PUCK_MAX_SPEED}
    if col_vy > {PUCK_MAX_SPEED}: col_vy = {PUCK_MAX_SPEED}
    if col_vy < -{PUCK_MAX_SPEED}: col_vy = -{PUCK_MAX_SPEED}
    puck_vx = col_vx
    puck_vy = col_vy
    poke({rect[PUCK_ID].x}, col_x)
    poke({rect[PUCK_ID].y}, col_y)

def collide(pad_id, pad_vx, pad_vy):
    padx = peek(rect_addr(pad_id) + {RECT_X})
    pady = peek(rect_addr(pad_id) + {RECT_Y})
    if (col_x + {PUCK_SIZE} > padx) & (col_x < padx + {PADDLE_SIZE}) & (col_y + {PUCK_SIZE} > pady) & (col_y < pady + {PADDLE_SIZE}):
        dx = (col_x + {PUCK_HALF}) - (padx + {PADDLE_HALF})
        dy = (col_y + {PUCK_HALF}) - (pady + {PADDLE_HALF})
        adx = dx
        if adx < 0: adx = -adx
        ady = dy
        if ady < 0: ady = -ady
        if adx > ady:
            if dx > 0:
                col_x = padx + {PADDLE_SIZE}
                if col_vx < 0: col_vx = -col_vx
                col_vx = col_vx + shra(pad_vx, 1)
                if col_vx < {PUCK_MIN_SPEED}: col_vx = {PUCK_MIN_SPEED}
            else:
                col_x = padx - {PUCK_SIZE}
                if col_vx > 0: col_vx = -col_vx
                col_vx = col_vx + shra(pad_vx, 1)
                if col_vx > -{PUCK_MIN_SPEED}: col_vx = -{PUCK_MIN_SPEED}
        else:
            if dy > 0:
                col_y = pady + {PADDLE_SIZE}
                if col_vy < 0: col_vy = -col_vy
                col_vy = col_vy + shra(pad_vy, 1)
                if col_vy < {PUCK_MIN_SPEED}: col_vy = {PUCK_MIN_SPEED}
            else:
                col_y = pady - {PUCK_SIZE}
                if col_vy > 0: col_vy = -col_vy
                col_vy = col_vy + shra(pad_vy, 1)
                if col_vy > -{PUCK_MIN_SPEED}: col_vy = -{PUCK_MIN_SPEED}

def reset_puck(d):
    poke({rect[PUCK_ID].x}, {PUCK_START_X})
    poke({rect[PUCK_ID].y}, {PUCK_START_Y})
    rng_state = (rng_state * 1101 + 12345) & 32767
    r = (rng_state >> 5) & 7
    if r >= {ANGLE_COUNT}:
        r -= {ANGLE_COUNT}
    vx = angle_vx[r]
    vy = angle_vy[r]
    if d < 0:
        vx = -vx
    if (rng_state >> 13) & 1:
        vy = -vy
    puck_vx = vx
    puck_vy = vy

def update_pips():
    i = 0
    while i < {WIN_SCORE}:
        addr = rect_addr({PLAYER_PIPS_ID} + i)
        c = {COL_OFF}
        if i < player_score:
            c = {COL_PLAYER}
        poke(addr + {RECT_COLOR}, c)
        addr = rect_addr({AI_PIPS_ID} + i)
        c = {COL_OFF}
        if i < ai_score:
            c = {COL_AI}
        poke(addr + {RECT_COLOR}, c)
        i += 1

def start_goal_anim(side):
    goal_anim_side = side
    goal_anim = 0
    poke({rect[PUCK_ID].x}, -100)
    poke({rect[PUCK_ID].y}, -100)
    if side == 0:
        goal_anim_cx0 = {FLYER_CX_RIGHT}
        goal_anim_pip = {PLAYER_PIPS_ID} + player_score - 1
        poke({rect[GOAL_FLYER_ID].addr + RECT_COLOR}, {COL_PLAYER})
    else:
        goal_anim_cx0 = {FLYER_CX_LEFT}
        goal_anim_pip = {AI_PIPS_ID} + ai_score - 1
        poke({rect[GOAL_FLYER_ID].addr + RECT_COLOR}, {COL_AI})
    goal_anim_cy0 = {FLYER_CY}
    addr_pip = rect_addr(goal_anim_pip)
    goal_anim_cx1 = peek(addr_pip + {RECT_X}) + {PIP_HALF}
    goal_anim_cy1 = peek(addr_pip + {RECT_Y}) + {PIP_HALF}
    addr_f = {rect[GOAL_FLYER_ID].addr}
    half0 = {FLYER_SIZE_START} >> 1
    poke(addr_f + {RECT_X}, goal_anim_cx0 - half0)
    poke(addr_f + {RECT_Y}, goal_anim_cy0 - half0)
    poke(addr_f + {RECT_W}, {FLYER_SIZE_START})
    poke(addr_f + {RECT_H}, {FLYER_SIZE_START})

def animate_goal():
    t = goal_anim
    dx = goal_anim_cx1 - goal_anim_cx0
    dy = goal_anim_cy1 - goal_anim_cy0
    dx_half = shra(dx, 1)
    dy_half = shra(dy, 1)
    cx = goal_anim_cx0 + shra(dx_half * t, 5)
    cy = goal_anim_cy0 + shra(dy_half * t, 5) - arc[t]
    size = {FLYER_SIZE_START} - ((({FLYER_SIZE_DELTA} * t + 32) >> 6))
    half = size >> 1
    addr_f = {rect[GOAL_FLYER_ID].addr}
    poke(addr_f + {RECT_X}, cx - half)
    poke(addr_f + {RECT_Y}, cy - half)
    poke(addr_f + {RECT_W}, size)
    poke(addr_f + {RECT_H}, size)
    goal_anim += 1
    if goal_anim > {GOAL_ANIM_FRAMES}:
        addr_pip = rect_addr(goal_anim_pip)
        c = {COL_PLAYER}
        if goal_anim_side == 1:
            c = {COL_AI}
        poke(addr_pip + {RECT_COLOR}, c)
        poke(addr_f + {RECT_X}, -100)
        goal_anim = -1
        pip_flash = 1
        pip_flash_side = goal_anim_side
        pip_flash_pip = goal_anim_pip
        pip_flash_count = {PIP_FLASH_COUNT}
        pip_flash_timer = {PIP_FLASH_PERIOD}

def animate_pip_flash():
    pip_flash_timer -= 1
    if pip_flash_timer > 0:
        return
    pip_flash_timer = {PIP_FLASH_PERIOD}
    pip_flash_count -= 1
    addr_pip = rect_addr(pip_flash_pip)
    c = {COL_PLAYER}
    if pip_flash_side == 1:
        c = {COL_AI}
    if pip_flash_count < 0:
        poke(addr_pip + {RECT_COLOR}, c)
        pip_flash = -1
        advance_after_goal(pip_flash_side)
        return
    cur = peek(addr_pip + {RECT_COLOR})
    if cur == c:
        poke(addr_pip + {RECT_COLOR}, {COL_OFF})
    else:
        poke(addr_pip + {RECT_COLOR}, c)

def advance_after_goal(side):
    if side == 0:
        if player_score >= {WIN_SCORE}:
            start_winner_banner(0)
        else:
            reset_puck(1)
    else:
        if ai_score >= {WIN_SCORE}:
            start_winner_banner(1)
        else:
            reset_puck(-1)

def start_winner_banner(side):
    c = {COL_PLAYER}
    if side == 1:
        c = {COL_AI}
    addr = {rect[WINNER_BANNER_ID].addr}
    poke(addr + {RECT_COLOR}, c)
    poke(addr + {RECT_X}, {BANNER_X})
    poke(addr + {RECT_Y}, {BANNER_Y})
    winner_banner = {BANNER_DURATION}
    banner_flash_count = {BANNER_FLASH_COUNT}
    banner_flash_timer = {BANNER_FLASH_PERIOD}
    winner_banner_side = side

def animate_winner():
    winner_banner -= 1
    if winner_banner <= 0:
        poke({rect[WINNER_BANNER_ID].addr + RECT_X}, -100)
        winner_banner = -1
        finished = 1
        finished_timer = {RESET_DELAY}
        return
    if banner_flash_count > 0:
        banner_flash_timer -= 1
        if banner_flash_timer <= 0:
            banner_flash_timer = {BANNER_FLASH_PERIOD}
            banner_flash_count -= 1
            addr = {rect[WINNER_BANNER_ID].addr}
            c = {COL_PLAYER}
            if winner_banner_side == 1:
                c = {COL_AI}
            cur = peek(addr + {RECT_COLOR})
            if cur == c:
                poke(addr + {RECT_COLOR}, {COL_OFF})
            else:
                poke(addr + {RECT_COLOR}, c)
'''

base = f'''
def copy(src, dst, size):
    end = src + size
    while src < end:
        poke(dst, peek(src))
        src += 1
        dst += 1

def rect_addr(i):
    return {RECT_MEM} + i * {RECT_SIZE}
'''

fields = f'''
false = 0
true = 1

player_score = 0
ai_score = 0
finished = 0
finished_timer = 0

player_vx = 0
player_vy = 0
ai_vx = 0
ai_vy = 0

puck_vx = -3
puck_vy = 0

col_x = 0
col_y = 0
col_vx = 0
col_vy = 0

ai_timer = 0
ai_target_x = {AI_HOME_X}
ai_target_y = {(SCREEN_H - PADDLE_SIZE) // 2}

rng_state = {RNG_SEED}
angle_vx = {ANGLE_VX}
angle_vy = {ANGLE_VY}
arc = {ARC}

goal_anim = -1
goal_anim_side = -1
goal_anim_cx0 = 0
goal_anim_cy0 = 0
goal_anim_cx1 = 0
goal_anim_cy1 = 0
goal_anim_pip = 0

pip_flash = -1
pip_flash_side = -1
pip_flash_pip = 0
pip_flash_count = 0
pip_flash_timer = 0

winner_banner = -1
winner_banner_side = -1
banner_flash_count = 0
banner_flash_timer = 0

rect_all = {RECTANGLES_ALL}
'''

save_game('airhockey.bin', main + base + fields)

# For Eblan (чтоб не забыть):
# python games\airhockey.py
# .\brus16.exe airhockey.bin