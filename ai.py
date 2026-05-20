def count_fruits(tile_list):
    fruit_counts = {}

    for tile in tile_list:
        if tile.fruit not in fruit_counts:
            fruit_counts[tile.fruit] = 0

        fruit_counts[tile.fruit] += 1

    return fruit_counts

def analyze_current_game(tiles, slot_tiles, current_level, slot_Limit, is_tile_available):
    """Print helpful information about the current board.

    Uses the board tiles, slot tiles, current level, slot limit, and availability function.
    Prints analysis to the terminal and does not change the game.
    """
    available_tiles = []

    for tile in tiles:
        if is_tile_available(tile):
            available_tiles.append(tile)

    slot_fruit_counts = count_fruits(slot_tiles)
    available_fruit_counts = count_fruits(available_tiles)

    one_tile_away = []
    can_complete_match = False

    for fruit in slot_fruit_counts:
        if slot_fruit_counts[fruit] == 2:
            one_tile_away.append(fruit)

            if fruit in available_fruit_counts:
                can_complete_match = True

    slots_left = slot_Limit - len(slot_tiles)
    close_to_game_over = slots_left <= 2

    print("----- Game Analysis -----")
    print("Current level:", current_level)
    print("Board tiles left:", len(tiles))
    print("Slot tiles:", len(slot_tiles))
    print("Slot limit:", slot_Limit)
    print("Slot fruit counts:", slot_fruit_counts)
    print("Available tiles:", len(available_tiles))
    print("Available fruit counts:", available_fruit_counts)
    print("Can complete a 3-match now:", can_complete_match)
    print("Fruits one tile away from matching:", one_tile_away)
    print("Close to game over:", close_to_game_over)
    print("Slots left before game over:", slots_left)
    print("-------------------------")

def suggest_best_move(tiles, slot_tiles, slot_Limit, is_tile_available, current_level=1, solution_path=None, player_move_history=None):
    """Suggest a fruit for the player to click next.

    Uses the current board, slot, slot limit, availability function, and optional solver path.
    Prints the hint and returns the suggested fruit and reason.
    """
    available_tiles = []

    for tile in tiles:
        if is_tile_available(tile):
            available_tiles.append(tile)

    slot_fruit_counts = count_fruits(slot_tiles)
    available_fruit_counts = count_fruits(available_tiles)
    slot_is_close_to_full = len(slot_tiles) >= 5

    suggested_fruit = None
    reason = ""
    warning = ""

    if slot_is_close_to_full:
        warning = "Slot is close to full. Avoid picking new fruit types."

    #For Level 2, follow the solver-approved path when that next fruit is clickable.
    if current_level==2 and solution_path is not None and player_move_history is not None:
        next_move_index = len(player_move_history)

        if next_move_index < len(solution_path):
            next_fruit = solution_path[next_move_index]

            if next_fruit in available_fruit_counts:
                suggested_fruit = next_fruit
                reason = "This follows the solver-approved solution path."

                print("----- AI Hint -----")
                print("Suggested fruit:", suggested_fruit)
                print("Reason:", reason)
                if warning != "":
                    print("Warning:", warning)
                print("-------------------")
                return suggested_fruit, reason

    #Best move: always finish a 3-match if possible.
    for fruit in slot_fruit_counts:
        if slot_fruit_counts[fruit] == 2 and fruit in available_fruit_counts:
            suggested_fruit = fruit
            reason = "This fruit can complete a 3-match."
            break

    #When the slot is close to full, avoid new fruit types.
    if suggested_fruit is None and slot_is_close_to_full:
        for fruit in slot_fruit_counts:
            if fruit in available_fruit_counts:
                suggested_fruit = fruit
                reason = "The slot is close to full, and this fruit is already in the slot."
                break

        if suggested_fruit is None:
            reason = "No safe move. Slot is close to full and no available tile can complete a 3-match."
            print("----- AI Hint -----")
            print("Suggested fruit: None")
            print("Reason:", reason)
            print("Slot fruit counts:", slot_fruit_counts)
            print("Available fruit counts:", available_fruit_counts)
            print("Warning:", warning)
            print("-------------------")
            return "No safe move", reason

    #If the slot is not close to full, still prefer a fruit already in the slot.
    if suggested_fruit is None and not slot_is_close_to_full and len(slot_fruit_counts) > 0:
        for fruit in slot_fruit_counts:
            if fruit in available_fruit_counts:
                suggested_fruit = fruit
                reason = "This fruit is already in the slot."
                break

    #If the slot is empty, or no slot fruit is available, pick the most common clickable fruit.
    if suggested_fruit is None and not slot_is_close_to_full and len(available_fruit_counts) > 0:
        most_count = 0

        for fruit in available_fruit_counts:
            if available_fruit_counts[fruit] > most_count:
                suggested_fruit = fruit
                most_count = available_fruit_counts[fruit]

        if slot_is_close_to_full:
            reason = "No slot fruit is available, so this is risky. This fruit appears most often among clickable tiles."
        elif len(slot_tiles) == 0:
            reason = "The slot is empty. This fruit appears most often among clickable tiles."
        else:
            reason = "No slot fruit is available. This fruit appears most often among clickable tiles."

    if suggested_fruit is None:
        suggested_fruit = "none"
        reason = "There are no clickable tiles right now."

    print("----- AI Hint -----")
    print("Suggested fruit:", suggested_fruit)
    print("Reason:", reason)
    if warning != "":
        print("Warning:", warning)
    print("-------------------")
    return suggested_fruit, reason
