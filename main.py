#Loading the pygame library so it can use the functions (windows ,events , graphics...)
import pygame
from levels import generate_level_tiles, can_solve_level, get_level_2_solution_path
from ai import analyze_current_game, suggest_best_move

#it needs a one time start up call to use and this prepares
# to display and input subsystem
pygame.init()

#Adding labels to the screen
font =pygame.font.SysFont(None,50)
hint_font = pygame.font.SysFont(None, 26)

#Setting the game window the size
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("静了个静")



# Bottom strip where moved ti3les are placed (wrapped onto multiple rows if needed)
SLOT_STEP_X = 85
SLOT_STEP_Y = 85
SLOT_COLS = 7

BOX_WIDTH = 700
BOX_HEIGHT = 160
BOX_X = (SCREEN_WIDTH - BOX_WIDTH) // 2
BOX_Y = 550

#in the inventory no more than 7 tiles
slot_Limit=7

#scores
score=0

#state
game_state="start"

#which level the player is currently on
current_level=1

#making the tiles in a lists
tiles=[]

#making a spot to put the items to be cancell if it have the same one's
slot_tiles=[]

#AI hint text shown on the screen after pressing H
ai_hint_fruit=""
ai_hint_reason=""
last_hint_state=None

#number of AI hints left in the current level
hints_left=0

#Fruit names the player has clicked this level
player_move_history=[]

#Solver-approved fruit order for Level 2
level_2_solution_path=[]

def start_level(level_number, reset_score=True):
    """Start one level and reset the level state.

    Uses level_number to ask levels.py for new tiles.
    Changes the global board, slot, hints, current level, and optional score.
    """
    global tiles, slot_tiles, game_state, score, current_level, ai_hint_fruit, ai_hint_reason, last_hint_state, hints_left, player_move_history, level_2_solution_path

    current_level = level_number
    tiles = generate_level_tiles(level_number)
    slot_tiles = []
    ai_hint_fruit = ""
    ai_hint_reason = ""
    last_hint_state = None
    player_move_history = []

    if current_level==2:
        level_2_solution_path = get_level_2_solution_path()
    else:
        level_2_solution_path = []

    if reset_score:
        score = 0

    if current_level==1:
        hints_left = 2
    else:
        hints_left = 5

    game_state = "playing"

def restart_game():
    """Restart the whole game from Level 1.

    Takes no inputs and changes the current game state by calling start_level(1).
    """
    #restart the whole game from Level 1
    start_level(1)



def reposition_slot_tiles():
    # 重新整理下面 slot 里的 tile 位置
    for i, tile in enumerate(slot_tiles):
        row = i // SLOT_COLS
        col = i % SLOT_COLS

        # how many tiles are in this row
        tiles_in_this_row = min(SLOT_COLS, len(slot_tiles) - row * SLOT_COLS)

        # width of this row of tiles
        row_width = (tiles_in_this_row - 1) * SLOT_STEP_X + tile.size

        # start x so this row is centered inside the box
        row_start_x = BOX_X + (BOX_WIDTH - row_width) // 2

        tile.x = row_start_x + col * SLOT_STEP_X
        tile.y = BOX_Y + 20 + row * SLOT_STEP_Y

def check_matches():
    """Remove 3 matching fruits from the slot.

    Uses the global slot_tiles list.
    Changes slot_tiles, score, and slot tile positions when a match is found.
    """
    global score

    for tile in slot_tiles:
        same_fruit_tiles = []

        for other_tile in slot_tiles:
            if other_tile.fruit == tile.fruit:
                same_fruit_tiles.append(other_tile)

        if len(same_fruit_tiles) == 3:
            for matched_tile in same_fruit_tiles:
                slot_tiles.remove(matched_tile)

            score += 10
            reposition_slot_tiles()
            return
def is_tile_available(tile):
    """Check if a tile can be clicked.

    Uses the tile being checked and the global tiles list.
    Returns True if no higher z tile overlaps it, otherwise returns False.
    """
    #check every tile on the board
    for other_tile in tiles:

        #if another tile is above this tile and covering it
        if other_tile.z > tile.z and tile.overlaps(other_tile):

            #then this tile is blocked
            return False
    #if no tile is blocking it, it is clickable
    return True

def get_hint_state():
    board_state = []

    for tile in sorted(tiles, key=lambda t: t.z):
        board_state.append((tile.fruit, tile.x, tile.y, tile.z))

    slot_state = []

    for tile in slot_tiles:
        slot_state.append(tile.fruit)

    return (tuple(board_state), tuple(slot_state))

#while is true the program will keep running and if false then the program will it
# which mean the window is close
running=True

while running :

    screen.fill((25,25,35))


    #loop/run everything one by one and if the user press the "X" window close/ program end
    for event in pygame.event.get():

        #restarting the game if the user press the key r
        if event.type==pygame.KEYDOWN:
            #SPACE starts Level 1 from the start screen
            if event.key==pygame.K_SPACE and game_state=="start":
                start_level(1)
            if event.key==pygame.K_r and game_state!="start":
                restart_game()
            #A prints a debug analysis in the terminal
            if event.key==pygame.K_a and game_state!="start":
                analyze_current_game(tiles, slot_tiles, current_level, slot_Limit, is_tile_available)
            #H prints a simple rule-based hint in the terminal
            if event.key==pygame.K_h and game_state!="start":
                current_hint_state = get_hint_state()

                if last_hint_state == current_hint_state and ai_hint_fruit != "":
                    print("----- AI Hint -----")
                    print("Suggested fruit:", ai_hint_fruit)
                    print("Reason:", ai_hint_reason)
                    print("-------------------")
                elif hints_left > 0:
                    ai_hint_fruit, ai_hint_reason = suggest_best_move(
                        tiles,
                        slot_tiles,
                        slot_Limit,
                        is_tile_available,
                        current_level,
                        level_2_solution_path,
                        player_move_history
                    )
                    last_hint_state = current_hint_state
                    hints_left -= 1
                else:
                    print("No hints left!")
                    ai_hint_fruit = "No hints left!"
                    ai_hint_reason = ""
                    last_hint_state = current_hint_state
            #S runs a simple solver test on the current board
            if event.key==pygame.K_s and game_state!="start":
                solver_result = can_solve_level(tiles, slot_Limit, slot_tiles)

                if solver_result["solved"]:
                    print("Solver result: probably solvable")
                else:
                    print("Solver result: not solved by AI")

                print("Number of simulated moves:", solver_result["moves"])
                print("Final simulated slot:", solver_result["final_slot"])
                print("Reason:", solver_result["reason"])
            #N only starts Level 2 after Level 1 has been cleared
            if event.key == pygame.K_n and game_state == "level clear" and current_level == 1:
                start_level(2, reset_score=False)

        if event.type==pygame.MOUSEBUTTONDOWN and game_state=="playing":
            mouse_pos=pygame.mouse.get_pos()

            for tile in sorted(tiles, key=lambda t: t.z, reverse=True):
                if tile.is_clicked(mouse_pos) and is_tile_available(tile):
                    print("Clicked")
                    tiles.remove(tile)
                    player_move_history.append(tile.fruit)

                    # Move this tile visually to the next free slot along the bottom
                    slot_tiles.append(tile)
                    reposition_slot_tiles()



                    check_matches()#this function will cancell the same tiles

                    if len(slot_tiles) > slot_Limit:
                        game_state="game over"
                    break




        if event.type == pygame.QUIT:
            running = False

    if game_state=="start":
        title_text = font.render("静了个静", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 170))
        screen.blit(title_text, title_rect)

        start_text = font.render("Press SPACE to Start", True, (255, 255, 255))
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, 250))
        screen.blit(start_text, start_rect)

        controls_text = hint_font.render("Controls:", True, (220, 220, 220))
        screen.blit(controls_text, (390, 340))

        analyze_text = hint_font.render("A = Analyze", True, (220, 220, 220))
        screen.blit(analyze_text, (390, 375))

        hint_text = hint_font.render("H = AI Hint", True, (220, 220, 220))
        screen.blit(hint_text, (390, 405))

        restart_text = hint_font.render("R = Restart", True, (220, 220, 220))
        screen.blit(restart_text, (390, 435))

        next_text = hint_font.render("N = Next Level", True, (220, 220, 220))
        screen.blit(next_text, (390, 465))

        pygame.display.update()
        continue

    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (40, 30))

    hints_text = font.render("Hints: " + str(hints_left), True, (255, 255, 255))
    screen.blit(hints_text, (40, 80))

    if len(tiles)==0 and len (slot_tiles)==0 and game_state=="playing":
        if current_level==1:
            game_state="level clear"
        else:
            game_state="win"

    #the box for this picked tiles
    pygame.draw.rect(
        screen,
        (45, 45, 60),
        (BOX_X, BOX_Y, BOX_WIDTH, BOX_HEIGHT)
    )

    pygame.draw.rect(
        screen,
        (200, 200, 200),
        (BOX_X, BOX_Y, BOX_WIDTH, BOX_HEIGHT),
        3
    )

    #this refreshes the window of everything is draw
    for tile in sorted(tiles, key=lambda t: t.z):
        tile.draw(screen, is_tile_available(tile))

    for tile in slot_tiles:
        tile.draw(screen)

    if ai_hint_fruit != "":
        hint_text = hint_font.render("AI Hint: " + ai_hint_fruit, True, (255, 255, 255))
        hint_rect = hint_text.get_rect(topright=(SCREEN_WIDTH - 30, 30))
        screen.blit(hint_text, hint_rect)

        reason_text = hint_font.render("Reason: " + ai_hint_reason, True, (220, 220, 220))
        reason_rect = reason_text.get_rect(topright=(SCREEN_WIDTH - 30, 60))
        screen.blit(reason_text, reason_rect)

    if game_state == "game over":
        text = font.render("Game Over", True, (255, 255, 255))
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 90))
        screen.blit(text, text_rect)

        restart_text = font.render("Press R to Restart", True, (255, 255, 255))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, 145))
        screen.blit(restart_text, restart_rect)

    if game_state == "level clear":
        text = font.render("Level 1 Clear! Press N for Level 2", True, (255, 255, 255))
        screen.blit(text, (230, 350))

    if game_state == "win":
        text = font.render("You Win!", True, (255, 255, 255))
        screen.blit(text, (400, 350))

        restart_text = font.render("Press R to Restart", True, (255, 255, 255))
        screen.blit(restart_text, (330, 410))
    pygame.display.update()

#end the game/program
pygame.quit()
