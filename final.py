#EH FINAL I hope i die WAAAAA
# Final Project - Text Adventure
# Computer Programming 1
# Boris game

player_health = 10
player_damage = 2
player_defense = 0
current_location = "Safe House"
inventory = []
game_running = True

# flags
has_bone = False
has_ink = False
has_wrench = False
has_plush = False

artist_done = False
abyss_done = False
lower_done = False
music_done = False
workshop_done = False
projectionist_done = False
alice_done = False


def show_stats():
    print("\n--- Stats ---")
    print("Health:", player_health)
    print("Damage:", player_damage)
    print("Defense:", player_defense)
    print("Location:", current_location)
    print("Inventory:", inventory)
    print("-------------")


def show_inventory():
    if len(inventory) == 0:
        print("You have nothing.")
    else:
        print("You are carrying:", inventory)


def fight(enemy_name, enemy_hp, enemy_dmg):
    global player_health

    print("\nA", enemy_name, "appears!")
    
    while enemy_hp > 0 and player_health > 0:
        print("\n1. Attack")
        print("2. Run")
        choice = input("What do you do? ")

        if choice == "1":
            enemy_hp = enemy_hp - player_damage
            print("You hit the enemy for", player_damage, "damage.")
        elif choice == "2":
            print("You ran away.")
            break
        else:
            print("Invalid choice.")

        if enemy_hp > 0:
            damage = enemy_dmg - player_defense
            if damage < 1:
                damage = 1
            player_health = player_health - damage
            print("The enemy hit you for", damage, "damage.")
            print("Your health is now:", player_health)

    if player_health <= 0:
        lose_game()
    elif enemy_hp <= 0:
        print("You defeated the", enemy_name)


def projectionist_fight():
    global player_health, has_bone

    print("\nThe Projectionist is here... he is too strong.")
    print("You need to survive and try to get the bone.")

    for i in range(1, 5):
        print("\nRound", i)
        print("1. Hide")
        print("2. Go for the bone")
        choice = input("> ")

        if choice == "2" and i >= 3:
            print("You grabbed the bone and escaped!")
            has_bone = True
            inventory.append("Bone")
            return
        else:
            player_health = player_health - 2
            print("Almost got caught... health now:", player_health)
            if player_health <= 0:
                lose_game()
                return


def check_win():
    if has_bone and has_ink and has_wrench and has_plush:
        print("\nYou put all the items into the Ink Machine...")
        print("Something happens... the machine goes quiet.")
        print("You think you won? (this part is still unfinished)")
        win_game()
    else:
        print("\nYou still need more items.")
        print("You need: Bone, Ink Bottle, Wrench, Bendy Plush")


def win_game():
    global game_running
    print("\n=== YOU WIN? ===")
    print("Play again? (yes/no)")
    answer = input("> ")
    if answer.lower() == "yes":
        restart()
    else:
        game_running = False
        print("Thanks for playing.")


def lose_game():
    global game_running
    print("\n=== YOU DIED ===")
    print("Try again? (yes/no)")
    answer = input("> ")
    if answer.lower() == "yes":
        restart()
    else:
        game_running = False


def restart():
    global player_health, player_damage, player_defense, current_location
    global inventory, has_bone, has_ink, has_wrench, has_plush
    global artist_done, abyss_done, lower_done, music_done
    global workshop_done, projectionist_done, alice_done

    player_health = 10
    player_damage = 2
    player_defense = 0
    current_location = "Safe House"
    inventory = []
    has_bone = False
    has_ink = False
    has_wrench = False
    has_plush = False
    artist_done = False
    abyss_done = False
    lower_done = False
    music_done = False
    workshop_done = False
    projectionist_done = False
    alice_done = False

    print("\nStarting over...")
    game_loop()


def show_room():
    global player_health, player_damage, player_defense
    global has_ink, has_wrench, has_plush
    global artist_done, abyss_done, lower_done, music_done
    global workshop_done, projectionist_done, alice_done

    if current_location == "Safe House":
        print("\nYou are in the Safe House. It feels okay for now.")

    elif current_location == "Studio":
        print("\nYou are in the Studio. Old drawings on the walls.")

    elif current_location == "Artist Rest":
        print("\nYou are in the Artist Rest.")
        if artist_done == False:
            fight("Lost One", 6, 2)
            artist_done = True
            player_health = player_health + 2
            print("You found some soup and healed a little.")

    elif current_location == "Abyss":
        print("\nYou are in the Abyss. It's dark.")
        if abyss_done == False:
            fight("Searcher", 8, 3)
            abyss_done = True

    elif current_location == "Lower Levels":
        print("\nYou are in the Lower Levels.")
        if lower_done == False:
            fight("Special Searcher", 10, 3)
            lower_done = True
            has_ink = True
            inventory.append("Ink Bottle")
            print("You got the Ink Bottle.")

    elif current_location == "Projectionist Floor":
        print("\nYou entered the Projectionist Floor.")
        if projectionist_done == False:
            projectionist_fight()
            projectionist_done = True

    elif current_location == "Music Department":
        print("\nYou are in the Music Department.")
        if music_done == False:
            fight("Sammy", 14, 4)
            music_done = True
            player_damage = player_damage + 1
            print("You feel a bit stronger.")

    elif current_location == "Tunnels":
        print("\nYou are in the Tunnels.")
        fight("Wilson Follower", 11, 3)

    elif current_location == "Gent Workshop":
        print("\nYou are in the Gent Workshop.")
        if workshop_done == False:
            fight("Wilson Follower", 12, 3)
            workshop_done = True
            has_wrench = True
            inventory.append("Wrench")
            player_defense = player_defense + 1
            print("You got the Wrench.")

    elif current_location == "Angel Stage":
        print("\nYou are on the Angel Stage...")
        if alice_done == False:
            fight("Cursed Alice", 22, 5)
            alice_done = True
            has_plush = True
            inventory.append("Bendy Plush")
            player_damage = player_damage + 2
            print("You somehow got the Bendy Plush.")

    elif current_location == "Ink Machine":
        check_win()

    else:
        print("\nYou are somewhere... (this room is not finished)")


def move():
    global current_location

    print("\nWhere do you want to go?")

    if current_location == "Safe House":
        print("Options: Studio, Artist Rest")
    elif current_location == "Studio":
        print("Options: Safe House, Artist Rest, Abyss")
    elif current_location == "Artist Rest":
        print("Options: Studio, Abyss")
    elif current_location == "Abyss":
        print("Options: Studio, Lower Levels, Projectionist Floor")
    elif current_location == "Lower Levels":
        print("Options: Abyss, Music Department, Gent Workshop")
    elif current_location == "Projectionist Floor":
        print("Options: Abyss")
    elif current_location == "Music Department":
        print("Options: Lower Levels, Tunnels")
    elif current_location == "Tunnels":
        print("Options: Music Department, Gent Workshop")
    elif current_location == "Gent Workshop":
        print("Options: Lower Levels, Tunnels, Angel Stage")
    elif current_location == "Angel Stage":
        print("Options: Gent Workshop, Ink Machine")
    elif current_location == "Ink Machine":
        print("You are at the end.")
    else:
        print("Nowhere to go really.")

    new_place = input("Type the place: ")
    current_location = new_place
    # I know this is not perfect but it works for now


def game_loop():
    global game_running

    while game_running:
        show_stats()
        show_room()

        print("\nWhat do you want to do?")
        print("1. Move")
        print("2. Inventory")
        print("3. Quit")

        choice = input("> ")

        if choice == "1":
            move()
        elif choice == "2":
            show_inventory()
        elif choice == "3":
            game_running = False
            print("Game closed.")
        else:
            print("Invalid option.")


# start
print("Henry never came.")
print("You are Boris. The cycle is broken.")
print("You have to explore the machine alone now...\n")

game_loop()
