LOCATIONS = ("Beach", "Jungle", "Cave", "Old Bridge", "Lighthouse")


def new_game(player_name):
    return {
        "player_name": player_name.strip() or "Explorer",
        "location": "Beach",
        "energy": 5,
        "inventory": [],
        "beacon_lit": False,
        "game_over": False,
        "won": False,
        "rested": False,
    }


def calculate_energy(current_energy, energy_used):
    return max(0, current_energy - energy_used)


def can_enter_lighthouse(has_lantern, energy):
    return has_lantern and energy >= 1


def move_player(state, destination):
    destination = destination.strip().title()
    current = state["location"]

    connections = {
        "Beach": ("Jungle",),
        "Jungle": ("Beach", "Cave", "Old Bridge"),
        "Cave": ("Jungle",),
        "Old Bridge": ("Jungle", "Lighthouse"),
        "Lighthouse": ("Old Bridge",),
    }

    if state["game_over"] or destination not in connections.get(current, ()):
        return False, "You cannot move there from here."

    if destination == "Old Bridge" and "rope" not in state["inventory"]:
        return False, "The bridge is unsafe. You need a rope."

    if destination == "Lighthouse" and "rope" not in state["inventory"]:
        return False, "You need a rope to cross the bridge."

    if state["energy"] <= 0:
        state["game_over"] = True
        return False, "You have no energy left."

    state["location"] = destination
    state["energy"] = calculate_energy(state["energy"], 1)

    if state["energy"] == 0:
        state["game_over"] = True
        return True, "You reached the location, but exhaustion overtakes you."

    return True, f"You moved to {destination}."


def collect_item(state, item):
    item = item.strip().lower()
    if state["game_over"]:
        return False, "The game is over."

    if item not in ("rope", "lantern"):
        return False, "That item is not available."

    if item in state["inventory"]:
        return False, f"You already collected the {item}."

    if item == "rope" and state["location"] != "Beach":
        return False, "The rope can be collected on the Beach."

    if item == "lantern" and state["location"] != "Cave":
        return False, "The lantern can be collected in the Cave."

    state["inventory"].append(item)
    return True, f"You collected the {item}."


def light_beacon(state):
    if state["game_over"]:
        return False, "The game is over."

    if state["location"] != "Lighthouse":
        return False, "You must be at the Lighthouse."

    if "lantern" not in state["inventory"]:
        return False, "You need a lantern to light the beacon."

    if state["energy"] <= 0:
        state["game_over"] = True
        return False, "You are too exhausted to light the beacon."

    state["beacon_lit"] = True
    state["game_over"] = True
    state["won"] = True
    return True, "The beacon shines across the sea! A rescue boat spots you. You win!"



def rest_at_cave(state):
    if state["game_over"]:
        return False, "The game is over."

    if state["location"] != "Cave":
        return False, "You can only rest safely in the Cave."

    if state["rested"]:
        return False, "You have already rested in the Cave."

    state["energy"] = min(5, state["energy"] + 2)
    state["rested"] = True
    return True, "You rest in the Cave and recover up to 2 energy."


def lose_if_exhausted(state):
    if state["energy"] <= 0 and not state["won"]:
        state["energy"] = 0
        state["game_over"] = True
        return True
    return False
