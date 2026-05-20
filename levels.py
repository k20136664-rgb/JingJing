import random
from tile import Tile

#making different colors so it can be random gen
fruits = ["watermelon", "strawberry", "blueberry", "lychee"]

#Level 2 has more fruit types.
#These numbers add up to 60 tiles.
level_2_fruit_counts = {
    "watermelon": 12,
    "strawberry": 12,
    "blueberry": 9,
    "lychee": 9,
    "mango": 6,
    "grape": 6,
    "pineapple": 6
}

level_2_solution_path = []

def create_level_2_fruit_order():
    """Create the fruit order for Level 2.

    Takes no inputs and uses level_2_fruit_counts.
    Returns a list of 60 fruit names in the order tiles will be placed.
    """
    #Start with empty spots for all 60 Level 2 tiles.
    tile_fruits = [None] * 60

    #Put a few random triples in high, early-clickable places.
    #This keeps the opening fair, but makes Level 2 look different each time.
    early_positions = [
        [38, 39, 40],
        [45, 46, 47],
        [57, 58, 59]
    ]

    possible_early_fruits = []

    for fruit in level_2_fruit_counts:
        if level_2_fruit_counts[fruit] >= 3:
            possible_early_fruits.append(fruit)

    selected_early_fruits = random.sample(possible_early_fruits, 3)

    remaining_counts = level_2_fruit_counts.copy()

    for group_index in range(len(early_positions)):
        fruit = selected_early_fruits[group_index]

        for index in early_positions[group_index]:
            tile_fruits[index] = fruit
            remaining_counts[fruit] -= 1

    remaining_fruits = []

    for fruit in remaining_counts:
        for i in range(remaining_counts[fruit]):
            remaining_fruits.append(fruit)

    random.shuffle(remaining_fruits)

    fruit_index = 0

    for i in range(len(tile_fruits)):
        if tile_fruits[i] is None:
            tile_fruits[i] = remaining_fruits[fruit_index]
            fruit_index += 1

    return tile_fruits

def generate_level_2_tiles(tile_fruits):
    """Create the Level 2 tile objects.

    Uses tile_fruits, a list of fruit names.
    Returns a list of Tile objects placed in the Level 2 layout.
    """
    level_tiles = []
    index = 0

    def add_tile_grid(start_x, start_y, cols, rows, step_x, step_y, layer, z_base):
        nonlocal index

        for y in range(rows):
            for x in range(cols):
                fruit = tile_fruits[index]
                z = z_base + y * cols + x
                tile = Tile(start_x + x * step_x, start_y + y * step_y, fruit, layer=layer, z=z)
                level_tiles.append(tile)
                index += 1

    # Middle main stack: 42 tiles total.
    # This is one clear pile with small shifts between layers.
    add_tile_grid(290, 120, 6, 3, 75, 75, 0, 0)    # 18 tiles
    add_tile_grid(360, 155, 4, 3, 75, 75, 1, 100)  # 12 tiles
    add_tile_grid(360, 200, 4, 2, 75, 75, 2, 200)  # 8 tiles
    add_tile_grid(430, 245, 2, 2, 75, 75, 3, 300)  # 4 tiles

    # Left helper stack: 6 tiles total.
    # It stays close to the middle.
    add_tile_grid(190, 210, 1, 3, 75, 75, 0, 400)  # 3 tiles
    add_tile_grid(215, 235, 1, 3, 75, 75, 1, 500)  # 3 tiles

    # Right helper stack: 6 tiles total.
    add_tile_grid(735, 210, 1, 3, 75, 75, 0, 600)  # 3 tiles
    add_tile_grid(710, 235, 1, 3, 75, 75, 1, 700)  # 3 tiles

    # Bottom helper stack: 6 tiles total.
    # It stays below the middle and above the inventory box.
    add_tile_grid(380, 430, 3, 1, 75, 75, 0, 800)  # 3 tiles
    add_tile_grid(405, 450, 3, 1, 75, 75, 1, 900)  # 3 tiles

    return level_tiles

def copy_tiles(tile_list):
    copied_tiles = []

    for tile in tile_list:
        copied_tile = Tile(tile.x, tile.y, tile.fruit, layer=tile.layer, z=tile.z)
        copied_tiles.append(copied_tile)

    return copied_tiles

def is_test_tile_available(tile, test_tiles):
    #This uses the same z and overlap idea as the real game.
    for other_tile in test_tiles:
        if other_tile.z > tile.z and tile.overlaps(other_tile):
            return False

    return True

def count_fruits(fruits_list):
    fruit_counts = {}

    for fruit in fruits_list:
        if fruit not in fruit_counts:
            fruit_counts[fruit] = 0

        fruit_counts[fruit] += 1

    return fruit_counts

def choose_test_tile(available_tiles, test_slot):
    slot_counts = count_fruits(test_slot)
    available_fruits = []

    for tile in available_tiles:
        available_fruits.append(tile.fruit)

    available_counts = count_fruits(available_fruits)

    #Best choice: finish a 3-match.
    for tile in available_tiles:
        if tile.fruit in slot_counts and slot_counts[tile.fruit] == 2:
            return tile

    #Second choice: pick a fruit already in the slot.
    for tile in available_tiles:
        if tile.fruit in slot_counts:
            return tile

    #Last choice: pick the most common available fruit.
    best_tile = available_tiles[0]
    best_count = available_counts[best_tile.fruit]

    for tile in available_tiles:
        if available_counts[tile.fruit] > best_count:
            best_tile = tile
            best_count = available_counts[tile.fruit]

    return best_tile

def remove_test_matches(test_slot):
    slot_counts = count_fruits(test_slot)

    for fruit in slot_counts:
        if slot_counts[fruit] == 3:
            for i in range(3):
                test_slot.remove(fruit)
            return

def can_solve_level(test_tiles, slot_limit, starting_slot=None):
    """Try to solve a level with simple AI rules.

    Uses a tile list, a slot limit, and an optional starting slot.
    Returns a result dictionary with success, moves, final slot, reason, and solution path.
    """
    #Copy tiles so the solver never changes the real game board.
    test_tiles = copy_tiles(test_tiles)
    test_slot = []

    if starting_slot is not None:
        for slot_item in starting_slot:
            if hasattr(slot_item, "fruit"):
                test_slot.append(slot_item.fruit)
            else:
                test_slot.append(slot_item)

    solution_path = []
    simulated_moves = 0

    while True:
        if len(test_tiles)==0 and len(test_slot)==0:
            return {
                "success": True,
                "solved": True,
                "moves": simulated_moves,
                "final_slot": test_slot,
                "reason": "All simulated tiles were cleared.",
                "solution_path": solution_path
            }

        if len(test_tiles)==0:
            return {
                "success": False,
                "solved": False,
                "moves": simulated_moves,
                "final_slot": test_slot,
                "reason": "No tiles left, but the simulated slot is not empty.",
                "solution_path": solution_path
            }

        available_tiles = []

        for tile in test_tiles:
            if is_test_tile_available(tile, test_tiles):
                available_tiles.append(tile)

        if len(available_tiles)==0:
            return {
                "success": False,
                "solved": False,
                "moves": simulated_moves,
                "final_slot": test_slot,
                "reason": "No available tiles.",
                "solution_path": solution_path
            }

        chosen_tile = choose_test_tile(available_tiles, test_slot)
        test_tiles.remove(chosen_tile)
        test_slot.append(chosen_tile.fruit)
        solution_path.append(chosen_tile.fruit)
        simulated_moves += 1

        remove_test_matches(test_slot)

        if len(test_slot) > slot_limit:
            return {
                "success": False,
                "solved": False,
                "moves": simulated_moves,
                "final_slot": test_slot,
                "reason": "Simulated slot went over the slot limit.",
                "solution_path": solution_path
            }

def generate_solvable_level_2():
    global level_2_solution_path
    last_level_tiles = []
    level_2_solution_path = []
    print("Generating Level 2...")

    for attempt in range(100):
        tile_fruits = create_level_2_fruit_order()
        level_tiles = generate_level_2_tiles(tile_fruits)
        last_level_tiles = level_tiles
        solver_result = can_solve_level(level_tiles, 7)

        if solver_result["success"]:
            level_2_solution_path = solver_result["solution_path"]
            print("Solver-approved Level 2 found after", attempt + 1, "attempts.")
            return level_tiles

    print("Warning: Could not find solver-approved Level 2.")
    return last_level_tiles

def get_level_2_solution_path():
    return level_2_solution_path

def generate_level_tiles(level_number):
    """Generate all tiles for the requested level.

    Uses level_number to choose Level 1 or Level 2.
    Returns a list of Tile objects for that level.
    """
    level_tiles = []
    tile_fruits = []

    if level_number==1:
        #Level 1 stays exactly the same: 4 fruits, 6 of each, 24 total tiles.
        for fruit in fruits:
            for i in range(6):
                tile_fruits.append(fruit)

        random.shuffle(tile_fruits)

        index = 0

        # bottom layer
        for y in range(3):
            for x in range(4):
                fruit = tile_fruits[index]

                tile = Tile(290 + x * 85, 180 + y * 85, fruit, layer=0)
                level_tiles.append(tile)

                index += 1

        # top layer
        for y in range(3):
            for x in range(4):
                fruit = tile_fruits[index]

                tile = Tile(330 + x * 85, 220 + y * 85, fruit, layer=1)
                level_tiles.append(tile)

                index += 1
    else:
        #Level 2 is checked by the simple solver before use.
        level_tiles = generate_solvable_level_2()

    return level_tiles
