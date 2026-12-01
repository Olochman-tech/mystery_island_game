from game import new_game, move_player, collect_item, light_beacon, rest_at_cave, lose_if_exhausted


def show_status(state):
    print(f"\nLocation: {state['location']}")
    print(f"Energy: {state['energy']}")
    inventory = ", ".join(state["inventory"]) if state["inventory"] else "empty"
    print(f"Inventory: {inventory}")


def play_game():
    print("=" * 42)
    print("MYSTERY ISLAND: THE LOST LIGHTHOUSE")
    print("=" * 42)
    name = input("What is your name, explorer? ").strip()
    state = new_game(name)

    print(f"\nWelcome, {state['player_name']}!")
    print("A storm has left you stranded on Mystery Island.")
    print("Find the rope and lantern, reach the Lighthouse, and light the beacon.")
    print("Every successful move costs 1 energy. You start with 5.")

    while not state["game_over"]:
        show_status(state)
        print("\n1. Move")
        print("2. Collect an item")
        print("3. Light the beacon")
        print("4. Rest in the Cave")
        print("5. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            destination = input("Where do you want to go? ").strip()
            moved, message = move_player(state, destination)
            print(message)
            if moved:
                lose_if_exhausted(state)
                if state["game_over"] and not state["won"]:
                    print("You have run out of energy. Game over.")
        elif choice == "2":
            item = input("Collect rope or lantern? ").strip()
            collected, message = collect_item(state, item)
            print(message)
        elif choice == "3":
            success, message = light_beacon(state)
            print(message)
        elif choice == "4":
            rested, message = rest_at_cave(state)
            print(message)
        elif choice == "5":
            state["game_over"] = True
            print("You leave the island adventure. Goodbye!")
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")

    if state["won"]:
        print(f"\nCongratulations, {state['player_name']}! You were rescued.")
    elif state["energy"] == 0:
        print(f"\n{state['player_name']}, your adventure has ended.")


def main():
    while True:
        play_game()
        answer = input("\nWould you like to play again? (y/n): ").strip().lower()
        if answer != "y":
            print("Thank you for playing Mystery Island!")
            break


if __name__ == "__main__":
    main()
