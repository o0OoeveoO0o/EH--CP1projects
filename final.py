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


def stats(h, d, de, l, b):
    print()
    print("Health:", h)
    print("Damage:", d)
    print("Defense:", de)
    print("Location:", l)
    print("Items:", b)
    print()


def show_bag(b):
    if len(b) == 0:
        print("nothing here")
    else:
        print(b)


def fight(enemy, hp, edmg, health, dmg, def_):
    print()
    print(enemy, "appeared")

    while hp > 0 and health > 0:
        print("1 Attack")
        print("2 Run")
        ch = input("? ")

        if ch == "1":
            hp = hp - dmg
            print("hit for", dmg)
        elif ch == "2":
            print("ran")
            break
        else:
            print("no")

        if hp > 0:
            hit = edmg - def_
            if hit < 1:
                hit = 1
            health = health - hit
            print("got hit", hit)
            print("hp:", health)

    return health


print("Henry never came")
print("cycle broken")
print("you are Boris")
print()

while run == True:

    stats(health, dmg, def_, loc, bag)

    if loc == "Safe House":
        print("Safe House")

    elif loc == "Studio":
        print("Studio")

    elif loc == "Artist Rest":
        print("Artist Rest")
        if art == False:
            health = fight("Lost One", 2, 1, health, dmg, def_)
            if health > 0:
                art = True
                health = health + 1
                print("soup +1")

    elif loc == "Abyss":
        print("Abyss")
        if ab == False:
            health = fight("Searcher", 2, 1, health, dmg, def_)
            if health > 0:
                ab = True
                print("found The Pan")
                pan = True
                dmg = dmg + 2
                bag.append("The Pan")

    elif loc == "Lower Levels":
        print("Lower Levels")
        if low == False:
            health = fight("Special Enemy", 2, 1, health, dmg, def_)
            if health > 0:
                low = True
                ink = True
                bag.append("Ink Bottle")
                print("got ink bottle")

    elif loc == "Projectionist Floor":
        print("Projectionist Floor")
        if proj == False:
            print("too strong, just survive")

            print("Round 1")
            print("1 Hide")
            print("2 Go for bone")
            c = input("> ")
            if c != "2":
                health = health - 1
                print("close...", health)

            if health > 0:
                print("Round 2")
                print("1 Hide")
                print("2 Go for bone")
                c = input("> ")
                if c != "2":
                    health = health - 1
                    print("close...", health)

            if health > 0:
                print("Round 3")
                print("1 Hide")
                print("2 Go for bone")
                c = input("> ")
                if c == "2":
                    print("got bone")
                    bone = True
                    bag.append("Bone")
                    proj = True
                else:
                    health = health - 1

    elif loc == "Music Department":
        print("Music Department")
        if mus == False:
            health = fight("Sammy", 2, 1, health, dmg, def_)
            if health > 0:
                mus = True
                dmg = dmg + 1
                print("stronger")

    elif loc == "Tunnels":
        print("Tunnels")
        health = fight("Wilson Follower", 7, 2, health, dmg, def_)

    elif loc == "Porter Floor":
        print("Porter Floor")
        if port == False:
            print("you are Porter")
            print("survive Wilson")

            print("R1")
            print("1 Hide")
            print("2 Run")
            c = input("> ")
            if c != "2":
                health = health - 1

            if health > 0:
                print("R2")
                print("1 Hide")
                print("2 Run")
                c = input("> ")
                if c != "2":
                    health = health - 1

            if health > 0:
                print("R3")
                print("1 Hide")
                print("2 Run")
                c = input("> ")
                if c == "2":
                    print("survived as Porter")
                    port = True
                else:
                    health = health - 1

            if port == True and sam == True and code == False:
                print("got paper")
                print("code is Idkwhat to put here")
                code = True
                bag.append("Tommy Code")

    elif loc == "Sammy Lawrence Floor":
        print("Sammy Lawrence Floor")
        if sam == False:
            print("you are Sammy")
            print("survive Ink Demon")

            print("round one")
            print("1 Hide")
            print("2 Run")
            c = input("> ")
            if c != "2":
                health = health - 1
                print("close", health)

            if health > 0:
                print("round two")
                print("1 Hide")
                print("2 Run")
                c = input("> ")
                if c != "2":
                    health = health - 1

            if health > 0:
                print("last round")
                print("1 Hide")
                print("2 Run")
                c = input("> ")
                if c == "2":
                    print("survived as Sammy")
                    sam = True
                else:
                    health = health - 1

            if port == True and sam == True and code == False:
                print("got the code paper")
                print("Idkwhat to put here")
                code = True
                bag.append("Tommy Code")

            if code == True and tommy == False:
                print("use tommy code? yes/no")
                a = input("> ")
                if a == "yes":
                    print("tommy gun on")
                    tommy = True
                    dmg = 1000
                    bag.append("Tommy Gun")
                    print("damage 1000")

    elif loc == "Gent Workshop":
        print("Gent Workshop")
        if work == False:
            health = fight("Wilson Follower", 7, 2, health, dmg, def_)
            if health > 0:
                work = True
                wrench = True
                bag.append("Wrench")
                if pipe == False:
                    pipe = True
                    dmg = dmg + 1
                    bag.append("Gent Pipe")
                    print("got wrench + pipe")
                else:
                    print("got wrench")

    elif loc == "Angel Stage":
        print("Angel Stage")
        if ali == False:
            print("Alice here")
            print("get the plush")

            print("1")
            print("1 Hide")
            print("2 Search")
            c = input("> ")
            if c != "2":
                health = health - 1

            if health > 0:
                print("2")
                print("1 Hide")
                print("2 Search")
                c = input("> ")
                if c != "2":
                    health = health - 1

            if health > 0:
                print("3")
                print("1 Hide")
                print("2 Search")
                c = input("> ")
                if c == "2":
                    print("got plush")
                    plush = True
                    bag.append("Bendy Plush")
                    ali = True
                else:
                    health = health - 1

    elif loc == "Floor 414":
        if f414 == False:
            print("Floor 414")
            health = fight("Ink Creature", 2, 1, health, dmg, def_)
            if health > 0:
                health = fight("Ink Creature", 2, 1, health, dmg, def_)
            if health > 0:
                health = fight("Ink Creature", 2, 1, health, dmg, def_)
            if health > 0:
                f414 = True
                print("survived")
        else:
            print("done already")

    elif loc == "Ink Machine":
        if bone and ink and wrench and plush:
            print("put items in")
            print("machine stops")
            print("free")
            print("YOU WIN")
            print("again? yes/no")
            a = input("> ")
            if a == "yes":
                health = 4
                dmg = 1
                def_ = 0
                loc = "Safe House"
                bag = []
                bone = False
                ink = False
                wrench = False
                plush = False
                code = False
                pipe = False
                pan = False
                tommy = False
                art = False
                ab = False
                low = False
                mus = False
                work = False
                proj = False
                port = False
                sam = False
                ali = False
                f414 = False
                print("restart")
            else:
                run = False
        else:
            print("missing stuff")
            print("need bone ink wrench plush")

    else:
        print("not ready")

    if health <= 0:
        print("YOU DIED")
        print("again? yes/no")
        a = input("> ")
        if a == "yes":
            health = 4
            dmg = 1
            def_ = 0
            loc = "Safe House"
            bag = []
            bone = False
            ink = False
            wrench = False
            plush = False
            code = False
            pipe = False
            pan = False
            tommy = False
            art = False
            ab = False
            low = False
            mus = False
            work = False
            proj = False
            port = False
            sam = False
            ali = False
            f414 = False
            print("restart")
        else:
            run = False

    if run == False:
        break

    print()
    print("1 Move")
    print("2 Items")
    print("3 Quit")
    c = input("> ")

    if c == "1":
        print("where?")
        if loc == "Safe House":
            print("Studio / Artist Rest")
        elif loc == "Studio":
            print("Safe House / Artist Rest / Abyss")
        elif loc == "Artist Rest":
            print("Studio / Abyss")
        elif loc == "Abyss":
            print("Studio / Lower Levels / Projectionist Floor")
        elif loc == "Lower Levels":
            print("Abyss / Music Department / Gent Workshop")
        elif loc == "Projectionist Floor":
            print("Abyss")
        elif loc == "Music Department":
            print("Lower Levels / Tunnels / Porter Floor")
        elif loc == "Tunnels":
            print("Music Department / Gent Workshop / Sammy Lawrence Floor")
        elif loc == "Porter Floor":
            print("Music Department")
        elif loc == "Sammy Lawrence Floor":
            print("Tunnels")
        elif loc == "Gent Workshop":
            print("Lower Levels / Tunnels / Angel Stage")
        elif loc == "Angel Stage":
            print("Gent Workshop / Floor 414 / Ink Machine")
        elif loc == "Floor 414":
            print("Angel Stage / Ink Machine")
        elif loc == "Ink Machine":
            print("end")
        else:
            print("idk")

        new = input("type: ")
        loc = new

    elif c == "2":
        show_bag(bag)

    elif c == "3":
        run = False
        print("closed")

    else:
        print("no")

#I putted so much effort in this project I hope you like it
