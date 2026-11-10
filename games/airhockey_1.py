from brus16 import *
import math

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

FLYER_SIZE_START = PUCK_SIZE
FLYER_SIZE_END = 10
FLYER_SIZE_DELTA = FLYER_SIZE_START - FLYER_SIZE_END

FLYER_CX_LEFT = FX_MIN + PUCK_HALF
FLYER_CX_RIGHT = FX_MAX - PUCK_HALF
FLYER_CY = SCREEN_H // 2

PIP_SIZE = 10
PIP_HALF = PIP_SIZE // 2
PIP_GAP = 6
PIP_Y = 8

PIP_FLASH_PERIOD = 6
PIP_FLASH_COUNT = 3

# ============ Loser pip fall ============
FALL_START_INTERVAL = 12          # 0.2 с при 60 fps
FALL_FLIGHT_TIME = 48             # 0.8 с
FALL_TOTAL_TIME = 6 * FALL_START_INTERVAL + FALL_FLIGHT_TIME   # 120
FALL_END_Y = SCREEN_H + PIP_SIZE  # 490
FALL_BUMP = 45

FALL_ARC = []
for p in range(FALL_FLIGHT_TIME + 1):
    bump = 4 * FALL_BUMP * p * (FALL_FLIGHT_TIME - p) // (FALL_FLIGHT_TIME * FALL_FLIGHT_TIME)
    fall = (FALL_END_Y - PIP_Y) * p * p // (FALL_FLIGHT_TIME * FALL_FLIGHT_TIME)
    FALL_ARC.append(PIP_Y - bump + fall)

FALL_ORDER = [6, 5, 4, 3, 2, 1, 0]

# ============ Winner banner & fly-in ============
BANNER_SIZE = 40
BANNER_X_START = SCREEN_W // 2 - BANNER_SIZE // 2   # 300
BANNER_Y_START = 8
BANNER_Y_END = (SCREEN_H - BANNER_SIZE) // 2   # = 220

BANNER_DURATION = 120
BANNER_FLASH_PERIOD = 10
BANNER_FLASH_COUNT = 6

WIN_START_INTERVAL = 30
WIN_FLIGHT_TIME = 32
WIN_TOTAL_TIME = 6 * WIN_START_INTERVAL + WIN_FLIGHT_TIME   # 212

PIP_FLIGHT_HEIGHT = 40
PIP_ARC = []
for p in range(WIN_FLIGHT_TIME + 1):
    v = PIP_FLIGHT_HEIGHT * 4 * p * (WIN_FLIGHT_TIME - p) // (WIN_FLIGHT_TIME * WIN_FLIGHT_TIME)
    PIP_ARC.append(v)

PLAYER_PIPS_X = [20 + i * (PIP_SIZE + PIP_GAP) for i in range(WIN_SCORE)]
AI_PIPS_X = [SCREEN_W - 20 - PIP_SIZE - i * (PIP_SIZE + PIP_GAP) for i in range(WIN_SCORE)]

def banner_y_at(t):
    return BANNER_Y_START + (BANNER_Y_END - BANNER_Y_START) * t // WIN_TOTAL_TIME

BANNER_POS_Y = [banner_y_at(t) for t in range(WIN_TOTAL_TIME + 1)]

def pip_final_pos(k):
    t_arrive = k * WIN_START_INTERVAL + WIN_FLIGHT_TIME
    by = banner_y_at(t_arrive)
    return BANNER_X_START + BANNER_SIZE // 2 - PIP_HALF, by + BANNER_SIZE // 2 - PIP_HALF

PLAYER_PIP_ORDER = [6, 5, 4, 3, 2, 1, 0]
AI_PIP_ORDER = [6, 5, 4, 3, 2, 1, 0]

def build_traj(order, pips_x):
    xs0, ys0, xq, yq = [], [], [], []
    for k, pip_idx in enumerate(order):
        x0 = pips_x[pip_idx]
        y0 = PIP_Y
        x1, y1 = pip_final_pos(k)
        xs0.append(x0)
        ys0.append(y0)
        xq.append((x1 - x0) * 64 // WIN_FLIGHT_TIME)
        yq.append((y1 - y0) * 64 // WIN_FLIGHT_TIME)
    return xs0, ys0, xq, yq

PLAYER_FLY_X0, PLAYER_FLY_Y0, PLAYER_FLY_XQ, PLAYER_FLY_YQ = build_traj(PLAYER_PIP_ORDER, PLAYER_PIPS_X)
AI_FLY_X0, AI_FLY_Y0, AI_FLY_XQ, AI_FLY_YQ = build_traj(AI_PIP_ORDER, AI_PIPS_X)

# ============ Crown dimensions ============
BANNER_SIZE_FINAL = BANNER_SIZE + 2 * WIN_SCORE
CROWN_BH = []
CROWN_TW = []
CROWN_CW = []
CROWN_CH = []
CROWN_CX = []
for s in range(BANNER_SIZE, BANNER_SIZE_FINAL + 1, 2):
    bh = s >> 2
    tw = s // 6
    cw = tw * 2
    ch = bh // 2
    cx = (s >> 1) - (cw >> 1)
    CROWN_BH.append(bh)
    CROWN_TW.append(tw)
    CROWN_CW.append(cw)
    CROWN_CH.append(ch)
    CROWN_CX.append(cx)

# ============ Colors ============
COL_WALL = rgb(0x7080a0)
COL_GOAL = rgb(0x40ff80)
COL_PLAYER = rgb(0x4080ff)
COL_AI = rgb(0xff4040)
COL_PUCK = rgb(0xffffff)
COL_OFF = rgb(0x202028)
COL_CENTER = rgb(0x505070)
COL_GRAY = rgb(0x808080)
COL_WALL_DIM = rgb(0x384050)
COL_PLAYER_DIM = rgb(0x204080)
COL_AI_DIM = rgb(0x802020)
COL_GOAL_DIM = rgb(0x208040)
COL_CROWN = rgb(0xffd040)

PLAYER_PALETTE = [
    rgb(0x6070a0),
    rgb(0x5078c0),
    rgb(0x4878d0),
    rgb(0x4278e0),
    rgb(0x4080f0),
    rgb(0x4088ff),
    COL_PLAYER,
]
AI_PALETTE = [
    rgb(0xa07060),
    rgb(0xc06858),
    rgb(0xd86050),
    rgb(0xe85848),
    rgb(0xf05048),
    rgb(0xf84848),
    COL_AI,
]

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
    PLAYER_PIPS += [1, PLAYER_PIPS_X[i], PIP_Y, PIP_SIZE, PIP_SIZE, COL_OFF]
AI_PIPS = []
for i in range(WIN_SCORE):
    AI_PIPS += [1, AI_PIPS_X[i], PIP_Y, PIP_SIZE, PIP_SIZE, COL_OFF]

GOAL_FLYER = [1, -100, -100, FLYER_SIZE_START, FLYER_SIZE_START, 0]
WINNER_BANNER = [1, -100, -100, BANNER_SIZE, BANNER_SIZE, 0]

CROWN_BASE = [1, -100, -100, 1, 1, COL_CROWN]
CROWN_L = [1, -100, -100, 1, 1, COL_CROWN]
CROWN_C = [1, -100, -100, 1, 1, COL_CROWN]
CROWN_R = [1, -100, -100, 1, 1, COL_CROWN]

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
CROWN_BASE_ID = next_id(WINNER_BANNER_ID, WINNER_BANNER)
CROWN_L_ID = next_id(CROWN_BASE_ID, CROWN_BASE)
CROWN_C_ID = next_id(CROWN_L_ID, CROWN_L)
CROWN_R_ID = next_id(CROWN_C_ID, CROWN_C)

RECTANGLES_ALL = (TOP_WALL + BOT_WALL + LEFT_WALL_T + LEFT_WALL_B +
                  RIGHT_WALL_T + RIGHT_WALL_B + LEFT_GOAL + RIGHT_GOAL +
                  CENTER_LINE + PLAYER_PAD + AI_PAD + PUCK +
                  PLAYER_PIPS + AI_PIPS + GOAL_FLYER + WINNER_BANNER +
                  CROWN_BASE + CROWN_L + CROWN_C + CROWN_R)

main = f'''
def main():
    setup()
    while true:
        if goal_anim >= 0:
            animate_goal()
        elif pip_flash >= 0:
            animate_pip_flash()
        elif loser_fall >= 0:
            animate_loser_fall()
        elif winner_anim >= 0:
            animate_winner_anim()
        elif winner_banner >= 0:
            animate_winner_flash()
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
    loser_fall = -1
    winner_anim = -1
    winner_banner = -1
    winner_banner_side = -1
    banner_flash_count = 0
    banner_flash_timer = 0
    copy(rect_all, {RECT_MEM}, {len(RECTANGLES_ALL)})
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

def predict_y(bx, by, vx, vy, target_x):
    if vx <= 0:
        return by
    px = bx
    py = by
    steps = 0
    while px < target_x:
        px += vx
        py += vy
        if py < {FY_MIN}:
            py = {FY_MIN}
            vy = -vy
        elif py > {FY_MAX - PUCK_SIZE}:
            py = {FY_MAX - PUCK_SIZE}
            vy = -vy
        steps += 1
        if steps > 60:
            return py
    return py

def move_ai():
    ai_timer -= 1
    if ai_timer <= 0:
        ai_delay = {AI_REACTION_DELAY}
        if player_score >= 4:
            ai_delay = 4
        if player_score >= 6:
            ai_delay = 2
        ai_timer = ai_delay

        puck_addr = rect_addr({PUCK_ID})
        bx = peek(puck_addr + {RECT_X})
        by = peek(puck_addr + {RECT_Y})

        if bx > {SCREEN_W // 2}:
            tx = bx + {PUCK_SIZE}
            ty = by + {PUCK_HALF} - {PADDLE_HALF}
        else:
            tx = {AI_HOME_X}
            if puck_vx > 0:
                ty = predict_y(bx, by, puck_vx, puck_vy, tx) + {PUCK_HALF} - {PADDLE_HALF}
            else:
                ty = by + {PUCK_HALF} - {PADDLE_HALF}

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

    puck_addr = rect_addr({PUCK_ID})
    bx = peek(puck_addr + {RECT_X})
    by = peek(puck_addr + {RECT_Y})
    if (px + {PADDLE_SIZE} > bx) & (px < bx + {PUCK_SIZE}) & (py + {PADDLE_SIZE} > by) & (py < by + {PUCK_SIZE}):
        if bx + {PUCK_SIZE} >= {FX_MAX} - 2:
            if px > peek(addr + {RECT_X}): px = peek(addr + {RECT_X})
        if bx <= {FX_MIN} + 2:
            if px < peek(addr + {RECT_X}): px = peek(addr + {RECT_X})
        if by + {PUCK_SIZE} >= {FY_MAX} - 2:
            if py > peek(addr + {RECT_Y}): py = peek(addr + {RECT_Y})
        if by <= {FY_MIN} + 2:
            if py < peek(addr + {RECT_Y}): py = peek(addr + {RECT_Y})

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

    if col_x < {FX_MIN}: col_x = {FX_MIN}
    if col_x > {FX_MAX - PUCK_SIZE}: col_x = {FX_MAX - PUCK_SIZE}
    if col_y < {FY_MIN}: col_y = {FY_MIN}
    if col_y > {FY_MAX - PUCK_SIZE}: col_y = {FY_MAX - PUCK_SIZE}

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
        
        if (col_x <= {FX_MIN} + 1) | (col_x >= {FX_MAX - PUCK_SIZE} - 1):
            if dy > 0:
                col_y = pady + {PADDLE_SIZE} + 2
                col_vy = {PUCK_MAX_SPEED}
            else:
                col_y = pady - {PUCK_SIZE} - 2
                col_vy = -{PUCK_MAX_SPEED}
            # И отталкиваем от стены
            if col_x <= {FX_MIN} + 1:
                col_x = {FX_MIN}
                col_vx = {PUCK_MAX_SPEED}
            else:
                col_x = {FX_MAX - PUCK_SIZE}
                col_vx = -{PUCK_MAX_SPEED}
            return
            
        if (col_y <= {FY_MIN} + 1) | (col_y >= {FY_MAX - PUCK_SIZE} - 1):
            if dx > 0:
                col_x = padx + {PADDLE_SIZE} + 2
                col_vx = {PUCK_MAX_SPEED}
            else:
                col_x = padx - {PUCK_SIZE} - 2
                col_vx = -{PUCK_MAX_SPEED}
            if col_y <= {FY_MIN} + 1:
                col_y = {FY_MIN}
                col_vy = {PUCK_MAX_SPEED}
            else:
                col_y = {FY_MAX - PUCK_SIZE}
                col_vy = -{PUCK_MAX_SPEED}
            return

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
            start_loser_fall(0)
        else:
            reset_puck(1)
    else:
        if ai_score >= {WIN_SCORE}:
            start_loser_fall(1)
        else:
            reset_puck(-1)

def start_loser_fall(winner_side):
    winner_banner_side = winner_side
    loser_fall = 0
    poke({rect[TOP_WALL_ID].addr + RECT_COLOR}, {COL_WALL_DIM})
    poke({rect[BOT_WALL_ID].addr + RECT_COLOR}, {COL_WALL_DIM})
    poke({rect[LEFT_WALL_T_ID].addr + RECT_COLOR}, {COL_WALL_DIM})
    poke({rect[LEFT_WALL_B_ID].addr + RECT_COLOR}, {COL_WALL_DIM})
    poke({rect[RIGHT_WALL_T_ID].addr + RECT_COLOR}, {COL_WALL_DIM})
    poke({rect[RIGHT_WALL_B_ID].addr + RECT_COLOR}, {COL_WALL_DIM})
    poke({rect[LEFT_GOAL_ID].addr + RECT_COLOR}, {COL_GOAL_DIM})
    poke({rect[RIGHT_GOAL_ID].addr + RECT_COLOR}, {COL_GOAL_DIM})
    poke({rect[PLAYER_PAD_ID].addr + RECT_COLOR}, {COL_PLAYER_DIM})
    poke({rect[AI_PAD_ID].addr + RECT_COLOR}, {COL_AI_DIM})

def animate_loser_fall():
    t = loser_fall
    loser_pips_id = {AI_PIPS_ID}
    if winner_banner_side == 1:
        loser_pips_id = {PLAYER_PIPS_ID}
    k = 0
    while k < 7:
        t_start = k * {FALL_START_INTERVAL}
        t_end = t_start + {FALL_FLIGHT_TIME}
        if (t >= t_start) & (t <= t_end):
            p = t - t_start
            pip_idx = fall_order[k]
            addr = rect_addr(loser_pips_id + pip_idx)
            poke(addr + {RECT_Y}, fall_arc[p])
        k += 1
    loser_fall += 1
    if loser_fall > {FALL_TOTAL_TIME}:
        loser_fall = -1
        start_winner_banner(winner_banner_side)

def draw_crown(bx, by, size):
    idx = (size - {BANNER_SIZE}) >> 1
    bh = crown_bh[idx]
    tw = crown_tw[idx]
    cw = crown_cw[idx]
    ch = crown_ch[idx]
    cx = crown_cx[idx]

    addr = {rect[CROWN_BASE_ID].addr}
    poke(addr + {RECT_X}, bx)
    poke(addr + {RECT_Y}, by - bh)
    poke(addr + {RECT_W}, size)
    poke(addr + {RECT_H}, bh)

    addr = {rect[CROWN_L_ID].addr}
    poke(addr + {RECT_X}, bx)
    poke(addr + {RECT_Y}, by - bh - bh + 1)
    poke(addr + {RECT_W}, tw)
    poke(addr + {RECT_H}, bh)

    addr = {rect[CROWN_C_ID].addr}
    poke(addr + {RECT_X}, bx + cx)
    poke(addr + {RECT_Y}, by - bh - ch + 1)
    poke(addr + {RECT_W}, cw)
    poke(addr + {RECT_H}, ch)

    addr = {rect[CROWN_R_ID].addr}
    poke(addr + {RECT_X}, bx + size - tw)
    poke(addr + {RECT_Y}, by - bh - bh + 1)
    poke(addr + {RECT_W}, tw)
    poke(addr + {RECT_H}, bh)

def start_winner_banner(side):
    addr = {rect[WINNER_BANNER_ID].addr}
    poke(addr + {RECT_COLOR}, {COL_GRAY})
    poke(addr + {RECT_X}, {BANNER_X_START})
    poke(addr + {RECT_Y}, {BANNER_Y_START})
    poke(addr + {RECT_W}, {BANNER_SIZE})
    poke(addr + {RECT_H}, {BANNER_SIZE})
    winner_anim = 0
    winner_banner_side = side
    winner_banner_size = {BANNER_SIZE}
    draw_crown({BANNER_X_START}, {BANNER_Y_START}, {BANNER_SIZE})

def animate_winner_anim():
    t = winner_anim
    addr_b = {rect[WINNER_BANNER_ID].addr}
    i = 0
    while i < 7:
        t_start = i * {WIN_START_INTERVAL}
        t_arrive = t_start + {WIN_FLIGHT_TIME}
        if t == t_arrive:
            if winner_banner_side == 0:
                pip_idx = player_pip_order[i]
                addr_pip = rect_addr({PLAYER_PIPS_ID} + pip_idx)
                c = player_palette[i]
            else:
                pip_idx = ai_pip_order[i]
                addr_pip = rect_addr({AI_PIPS_ID} + pip_idx)
                c = ai_palette[i]
            poke(addr_pip + {RECT_X}, -100)
            poke(addr_b + {RECT_COLOR}, c)
            winner_banner_size += 2
        elif (t >= t_start) & (t < t_arrive):
            p = t - t_start
            if winner_banner_side == 0:
                pip_idx = player_pip_order[i]
                x0 = player_fly_x0[i]
                y0 = player_fly_y0[i]
                xq = player_fly_xq[i]
                yq = player_fly_yq[i]
                addr_pip = rect_addr({PLAYER_PIPS_ID} + pip_idx)
            else:
                pip_idx = ai_pip_order[i]
                x0 = ai_fly_x0[i]
                y0 = ai_fly_y0[i]
                xq = ai_fly_xq[i]
                yq = ai_fly_yq[i]
                addr_pip = rect_addr({AI_PIPS_ID} + pip_idx)
            dx_shifted = shra(xq * p, 6)
            dy_shifted = shra(yq * p, 6)
            px = x0 + dx_shifted
            py = y0 + dy_shifted + pip_arc[p]
            poke(addr_pip + {RECT_X}, px)
            poke(addr_pip + {RECT_Y}, py)
        i += 1

    bx = {SCREEN_W // 2} - (winner_banner_size >> 1)
    by = banner_pos_y[t] + ({BANNER_SIZE} >> 1) - (winner_banner_size >> 1)
    poke(addr_b + {RECT_X}, bx)
    poke(addr_b + {RECT_Y}, by)
    poke(addr_b + {RECT_W}, winner_banner_size)
    poke(addr_b + {RECT_H}, winner_banner_size)
    draw_crown(bx, by, winner_banner_size)

    winner_anim += 1
    if winner_anim > {WIN_TOTAL_TIME}:
        winner_anim = -1
        winner_banner = {BANNER_DURATION}
        banner_flash_count = {BANNER_FLASH_COUNT}
        banner_flash_timer = {BANNER_FLASH_PERIOD}

def animate_winner_flash():
    winner_banner -= 1
    if winner_banner <= 0:
        poke({rect[WINNER_BANNER_ID].addr + RECT_X}, -100)
        poke({rect[CROWN_BASE_ID].addr + RECT_X}, -100)
        poke({rect[CROWN_L_ID].addr + RECT_X}, -100)
        poke({rect[CROWN_C_ID].addr + RECT_X}, -100)
        poke({rect[CROWN_R_ID].addr + RECT_X}, -100)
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

winner_anim = -1
winner_banner = -1
winner_banner_side = -1
banner_flash_count = 0
banner_flash_timer = 0

loser_fall = -1
fall_arc = {FALL_ARC}
fall_order = {FALL_ORDER}
winner_banner_size = 0

pip_arc = {PIP_ARC}
banner_pos_y = {BANNER_POS_Y}

crown_bh = {CROWN_BH}
crown_tw = {CROWN_TW}
crown_cw = {CROWN_CW}
crown_ch = {CROWN_CH}
crown_cx = {CROWN_CX}

player_pip_order = {PLAYER_PIP_ORDER}
player_fly_x0 = {PLAYER_FLY_X0}
player_fly_y0 = {PLAYER_FLY_Y0}
player_fly_xq = {PLAYER_FLY_XQ}
player_fly_yq = {PLAYER_FLY_YQ}
player_palette = {PLAYER_PALETTE}

ai_pip_order = {AI_PIP_ORDER}
ai_fly_x0 = {AI_FLY_X0}
ai_fly_y0 = {AI_FLY_Y0}
ai_fly_xq = {AI_FLY_XQ}
ai_fly_yq = {AI_FLY_YQ}
ai_palette = {AI_PALETTE}

rect_all = {RECTANGLES_ALL}
'''

save_game('airhockey.bin', main + base + fields)

# python games\airhockey_1.py
# .\brus16.exe airhockey.bin