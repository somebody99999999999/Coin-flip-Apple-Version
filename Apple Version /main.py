import os
import time
import random
import sys
import termios
import tty


# Just removes the dumb text that just appears at the top of the terminal
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_screen()


# Makes it so that they can't type during the slowTypeing so the game doesn't break
def clearKeyboard():
    if sys.stdin.isatty():
        termios.tcflush(sys.stdin.fileno(), termios.TCIFLUSH)


# Saves the terminal settings so they can be restored later.
keyboardSettings = None


# Blocks keyboard input from showing up during animations so the game don't break.
def startKeyboardBlock():
    global keyboardSettings

    if not sys.stdin.isatty():
        return

    fd = sys.stdin.fileno()

    if keyboardSettings is None:
        keyboardSettings= termios.tcgetattr(fd)


    # Turns off key display while keeping the animation/slowTyping or slowTypingBlocked when it is running.
    tty.setcbreak(fd)
    settings = termios.tcgetattr(fd)
    settings[3] &= ~(termios.ECHO | termios.ECHONL)
    termios.tcsetattr(fd, termios.TCSANOW, settings)
    termios.tcflush(fd, termios.TCIFLUSH)


# Restores the terminals settings so keyboard input works normally again.
def stopKeyboardBlock():
    global keyboardSettings

    if keyboardSettings is not None:
        fd = sys.stdin.fileno()
        termios.tcflush(fd, termios.TCIFLUSH)
        termios.tcsetattr(fd, termios.TCSADRAIN, keyboardSettings)
        keyboardSettings = None


# Displays text one character at a time.
def slowTyping(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)


# Stops keys pressed during the animation from showing up or affecting the next input.
def slowTypingBlocked(text, delay=0.03):
    if not sys.stdin.isatty():
        slowTyping(text, delay)
        return

    # Saves the terminal settings so they can be restored when the animation ends.
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    try:
        # Switchs back to slowTyping Here
        tty.setcbreak(fd)

          
        new_settings = termios.tcgetattr(fd)
        new_settings[3] &= ~termios.ECHO
        termios.tcsetattr(fd, termios.TCSANOW, new_settings)

        # Gets rid of anything that was typed before slowTyping starts
        termios.tcflush(fd,termios.TCIFLUSH)
        slowTyping(text, delay)


    finally:
        termios.tcflush(fd, termios.TCIFLUSH)

        # Restores the terminal back to how it was before input was blocked
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


# Where I planned out how it would look
# ==========================================
#             COIN FLIP: JACKPOT
# ==========================================

# ==========================================
#     How the coin looks on both sides
# ==========================================

def show_coin(side):
    if side == "HEADS":
        print("       .-----------.")
        print("      /  _________  \\")
        print("     |  /         \\  |")
        print("     | |   HEADS   | |")
        print("     |  \\_________/  |")
        print("      \\             /")
        print("       '-----------'")
    else:
        print("       .-----------.")
        print("      /  _________  \\")
        print("     |  /         \\  |")
        print("     | |   TAILS   | |")
        print("     |  \\_________/  |")
        print("      \\             /")
        print("       '-----------'")


# ==========================================
#          MAIN MENU - TITLE SCREEN
# ==========================================

clearKeyboard()
clear_screen()
slowTypingBlocked("-------------------------------------\n", 0.02)
slowTypingBlocked("       Coin Flip: Jackpot\n", 0.04)
slowTypingBlocked("-------------------------------------\n", 0.02)
slowTypingBlocked("           .-------.\n")
slowTypingBlocked("          /         \\\n")
slowTypingBlocked("         |  HEADS    |\n")
slowTypingBlocked("         |  or TAILS |\n")
slowTypingBlocked("          \\         /\n")
slowTypingBlocked("           '-------'\n\n")


clearKeyboard()
firstchoice = input("\nType Start to begin the game or Credits to see them \n\n> ").strip().title()

while not firstchoice:

    clear_screen()
    clear_screen()
    clearKeyboard()
    slowTypingBlocked("-------------------------------------\n", 0.02)
    slowTypingBlocked("       Coin Flip: Jackpot\n", 0.04)
    slowTypingBlocked("-------------------------------------\n", 0.02)
    slowTypingBlocked("           .-------.\n")
    slowTypingBlocked("          /         \\\n")
    slowTypingBlocked("         |  HEADS    |\n")
    slowTypingBlocked("         |  or TAILS |\n")
    slowTypingBlocked("          \\         /\n")
    slowTypingBlocked("           '-------'\n\n")

    clearKeyboard()
    firstchoice = input("\nType Start to begin the game or Credits to see them \n\n> ").strip().title()
    continue

clear_screen()
# ==========================================
#                PLAY GAME
# ==========================================

if firstchoice == 'Start':

    clear_screen()

    slowTypingBlocked("Beginning the game...", 0.05)
    time.sleep(1)
    clear_screen()

    # Player statistics - stats
    coins = 0
    total_flips = 0
    heads_count = 0
    tails_count = 0

    # Upgrade variables - Upgrades
    multiplier = 1.5
    multiplier_level = 0
    multiplier_cost = 5

    jackpot_level = 0
    jackpot_cost = 15

    # Prestige variables - Prestige
    prestige_points = 0
    prestige_requirement = 1000

    # Main game loop - The whole game
    running = True

    while running:
        clear_screen()

        # Calculate the permanent prestige bonus.
        prestige_bonus = 1 + (prestige_points * 0.10)

        print("-------------------------------------")
        print("        COIN FLIP: JACKPOT")
        print("-------------------------------------")
        print("              .-------.")
        print("             /         \\")
        print("            |   COIN    |")
        print("             \\         /")
        print("              '-------'")
        print()
       
        # Display the players stats.
        print(f"Coins: {coins}")
        print(f"Total Flips: {total_flips}")
        print(f"Heads: {heads_count}")
        print(f"Tails: {tails_count}\n")
        print(f"Multiplier: x{multiplier:.1f}")
        print(f"Jackpot Level: {jackpot_level}\n")
        print(f"Prestige Points: {prestige_points}")
        print(f"Prestige Bonus: x{prestige_bonus:.2f}")
        print(f"\nYou Can Prestige At: {prestige_requirement} coins\n")

        # Show the result percentages after the first flip.
        if total_flips > 0:
            print(
                f"Heads Rate: "
                f"{heads_count / total_flips * 100:.1f}%"
            )
            print(
                f"Tails Rate: "
                f"{tails_count / total_flips * 100:.1f}%"
            )

        print("\n-------------------------------------")
        print("            THE SHOP")
        print("-------------------------------------")
        print("1. Flip the Coin\n")
        print(
            f"2. Multiplier Upgrade - Level {multiplier_level}"
            f" - Cost: {multiplier_cost} coins\n"
        )
        print(
            f"3. Jackpot Upgrade - Level {jackpot_level}"
            f" - Cost: {jackpot_cost} coins\n"
        )
        print("4. View Stats\n")
        print("5. Prestige\n")
        print("6. Reset Game\n")
        print("7. Quit")

        command = input("\nChoose an option\n> ").strip().lower()

        if not command:
            clearKeyboard()
            continue

        # ----------------------------------
        #      OPTION 1: FLIP THE COIN
        # ----------------------------------
        if command == "1":

            clear_screen()
            clear_screen()
            
            clearKeyboard()

            # Controls how fast the text goes by in the terminal - the 0.20 and beyond
            slowTypingBlocked("Flipping the coin now", 0.10)
            slowTypingBlocked("...\n\n", 0.25)
            clearKeyboard()

            # Choose heads or tails randomly.
            result = random.choice(["HEADS", "TAILS"])

            # Update the flip statistics - stats
            total_flips += 1

            if result == "HEADS":
                heads_count += 1
            else:
                tails_count += 1

            # Calculate the reward.
            reward = max(1, int(multiplier * prestige_bonus))

            # Jackpot upgrades provides a better chance for bonus coins - extra coins.
            jackpot_chance = min(10 + jackpot_level * 5, 50)

            # Need two because it won't fully clear the screen with only one
            clear_screen()
            clear_screen()
            print("------------------------------------")
            print(f"        IT LANDED ON {result}!")
            print("------------------------------------")

            show_coin(result)

            coins += reward
            print(f"\nYou earned {reward} coins!")

            # Check whether the player got a jackpot bonus.
            if random.randint(1, 100) <= jackpot_chance:
                bonus = reward * 3
                coins += bonus
                print(f"JACKPOT! Bonus +{bonus} coins!")

            input("\nPress Enter to continue...")
            clear_screen()

        # ----------------------------------
        #    OPTION 2: MULTIPLIER UPGRADE
        # ----------------------------------
        elif command == "2":

            if coins >= multiplier_cost:
                coins -= multiplier_cost
                multiplier_level += 1
                multiplier += 1.5

                # How each new upgrade costs more.
                multiplier_cost = int(multiplier_cost * 2)

                print("\nMultiplier upgraded!")
                print(f"New multiplier: x{multiplier:.1f}")
            else:
                print("\nNot enough coins!")

            time.sleep(1.2)

        # ----------------------------------
        #    OPTION 3: JACKPOT UPGRADES
        # ----------------------------------
        elif command == "3":

            if coins >= jackpot_cost:
                coins -= jackpot_cost
                jackpot_level += 1


                jackpot_cost = int(jackpot_cost * 2.5)

                print("\nJackpot upgraded!\n")
                print("Your chance of a bonus is now higher!")
            else:
                print("\nNot enough coins!")

            time.sleep(1.45)

        # ----------------------------------
        #     OPTION 4: VIEW STATISTICS
        # ----------------------------------
        elif command == "4":

            clear_screen()
            clear_screen()
            print("========== STATISTICS ==========")
            print(f"Total flips: {total_flips}\n")
            print(f"Heads: {heads_count}")
            print(f"Tails: {tails_count}\n")
            print(f"Current Coins: {coins}\n")

            if total_flips > 0:
                print(
                    f"Heads: "
                    f"{heads_count / total_flips * 100:.1f}%"
                )
                print(
                    f"Tails: "
                    f"{tails_count / total_flips * 100:.1f}%"
                )
            else:
                print("You must flip the coin to begin!")

            print("================================")
            input("\nPress Enter to return to the shop...")
            clear_screen()

        # ----------------------------------
        #        OPTION 5: PRESTIGE
        # ----------------------------------
        elif command == "5":

            if coins >= prestige_requirement:

                # Prestige increases permanent bonus points.
                prestige_points += 1.5

                # Reset coins and upgrades.
                coins = 0
                multiplier = 1.5
                multiplier_level = 0
                multiplier_cost = 10

                jackpot_level = 0
                jackpot_cost = 25

                # Make the next prestige more difficult.
                prestige_requirement *= 1.5

                print("\nPRESTIGE SUCCESSFUL!\n")
                print(f"Prestige points: {prestige_points}\n")
                print("Your permanent bonus has increased!")
                time.sleep(3.2)

            else:
                print(
                    f"\nYou need {prestige_requirement} coins "
                    f"to prestige!"
                )

            time.sleep(1.45)

        # ----------------------------------
        #     OPTION 6: RESET THE GAME
        # ----------------------------------
        elif command == "6":

            confirm = input("\nReset all progress? Type yes to confirm: ").strip().lower()
            
            if confirm == "yes":
                clear_screen()
                coins = 0
                total_flips = 0
                heads_count = 0
                tails_count = 0

                multiplier = 1.5
                multiplier_level = 0
                multiplier_cost = 5

                jackpot_level = 0
                jackpot_cost = 15

                prestige_points = 0
                prestige_requirement = 1000

                print("\nGame reset successfully!")
                time.sleep(1.42)
            else:
                print("\nReset cancelled.")
                time.sleep(1.25)
                clear_screen()

        # --------------------------------
        #          OPTION 7: QUIT
        # --------------------------------
        elif command == "7":

            clear_screen()
            clear_screen()
            slowTypingBlocked("The coin stops spinning...\n\n", 0.04)
            slowTypingBlocked("\nThanks for playing Jackpot!\n", 0.04)

            time.sleep(1.60)
            clear_screen()
            clear_screen()

            slowTypingBlocked("\nIf you wish to play again\n\n", 0.04)
            slowTypingBlocked("\nPress the up arrow and the return/enter button's one after another\n\n\n", 0.04)
            
            # Just stops the main game from running
            running = False


        # --------------------------------
        #          INVALID INPUT
        # --------------------------------
        else:
            # If they pick anything other then the vaild one to seven options this happens
            print("\nInvalid option!\nYou need to Choose from 1-7.")


            if not command:
             clearKeyboard()
            continue

            time.sleep(2)


# ----------------------------------
#            CREDITS
# ----------------------------------
elif firstchoice == 'Credits':

    startKeyboardBlock()
    clearKeyboard()
    clear_screen()
    slowTypingBlocked("-----------\n", delay=0.05)
    slowTypingBlocked("  Credits", delay=0.1)
    slowTypingBlocked("\n-----------\n", delay=0.05)
    slowTypingBlocked("\nDeveloper - Eduardo R.\n", delay=0.05)
    slowTypingBlocked("\nPast names - LUCKY STREAK\n\n", delay=0.05)
    time.sleep(3.0)
    stopKeyboardBlock()
    clearKeyboard()
    clear_screen()

    startKeyboardBlock()
    clearKeyboard()
    clear_screen()
    slowTypingBlocked("\nBut wait there's more...")
    time.sleep(3)
    clearKeyboard()
    clear_screen()
    clear_screen()

    slowTyping("-----------\n", delay=0.05)
    slowTypingBlocked("  Credits", delay=0.1)
    slowTyping("\n-----------\n", delay=0.05)
    clearKeyboard()

    slowTypingBlocked("\nI had gotten the inspiration for this project\n\n")
    time.sleep(2)

    slowTypingBlocked("From Brian Le's - Honey The Bunny Game\n\n")
    time.sleep(2)
    
    slowTypingBlocked("So I'll just like to thank him for the inspiration that I got from his game\n\n\n", delay=0.05)
    time.sleep(2.5)
    clear_screen()
    clear_screen()

    slowTypingBlocked("\nIf you wish to play the OG and his game...\n\n")
    time.sleep(2.5)

    slowTypingBlocked("\nJust press the enter or return button to do so\n\n")
    clear_screen()
    stopKeyboardBlock()
    input("")
    startKeyboardBlock()
    clear_screen()

    slowTypingBlocked("You can just click the link as it appears or when it gets the link to it\n\n")
    time.sleep(3.49)
    clear_screen()

    slowTypingBlocked("Getting Link Now...\n")
    time.sleep(3.2)
    clear_screen()

    slowTypingBlocked("Link Found...\n")
    time.sleep(2.5)

    slowTypingBlocked("\nPrinting Link Now...\n")
    time.sleep(2.5)

    clearKeyboard()
    print("\nhttps://github.com/BrianSE-crtl/Cookie_Clicker\n")
    stopKeyboardBlock()