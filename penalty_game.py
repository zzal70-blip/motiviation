import random

directions = ["left", "center", "right"]
player_score = 0
computer_score = 0

print("Penalty Shootout")
print("There are five shots.")

for shot in range(1, 6):
    print(f"\nShot {shot}")

    print("Choose your shot direction:")
    print("1. Left")
    print("2. Center")
    print("3. Right")

    choice = input("Your choice: ")

    match choice:
        case "1":
            shot_direction = "left"
        case "2":
            shot_direction = "center"
        case "3":
            shot_direction = "right"
        case _:
            print("Invalid choice. Shot counted as a miss.")
            shot_direction = "invalid"

    goalkeeper_direction = random.choice(directions)

    if shot_direction == "invalid":
        print("No goal.")
    elif shot_direction == goalkeeper_direction:
        print("The goalkeeper saved the shot!")
    else:
        print("Goal!")
        player_score += 1

    computer_shot = random.choice(directions)
    print("\nThe computer is taking its shot.")
    print("Choose the goalkeeper direction:")
    print("1. Left")
    print("2. Center")
    print("3. Right")

    keeper_choice = input("Your choice: ")

    match keeper_choice:
        case "1":
            player_keeper = "left"
        case "2":
            player_keeper = "center"
        case "3":
            player_keeper = "right"
        case _:
            player_keeper = "invalid"

    if player_keeper == computer_shot:
        print("You saved the shot!")
    else:
        print("The computer scored!")
        computer_score += 1

    print("Score:", player_score, "-", computer_score)

print("\nFinal result:")
print("You:", player_score)
print("Computer:", computer_score)

match True:
    case _ if player_score > computer_score:
        print("You win!")
    case _ if player_score < computer_score:
        print("The computer wins!")
    case _:
        print("The match is a draw.")
