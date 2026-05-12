# =========================================
# MULTI-SPORT SCOREBOARD
# Basketball / Football / Hockey
# Python 101 Practice Project
# =========================================

print("====================================")
print("        MULTI-SPORT SCOREBOARD")
print("====================================")

# Team setup
home_team = input("Enter Home Team Name: ")
away_team = input("Enter Away Team Name: ")

home_score = 0
away_score = 0

game_running = True

while game_running:
    print()
    print("======== SELECT SPORT ========")
    print("1. Basketball")
    print("2. Football")
    print("3. Hockey")
    print("4. View Scoreboard")
    print("5. End Game")

    sport_choice = input("Choose an option: ")

    # -------------------------------
    # BASKETBALL SCORING
    # -------------------------------
    if sport_choice == "1":
        print()
        print("======== BASKETBALL MENU ========")
        print("1. Free Throw = 1 point")
        print("2. Field Goal = 2 points")
        print("3. Three Pointer = 3 points")

        score_choice = input("Choose scoring play: ")
        team_choice = input("Who scored? home/away: ")

        points = 0

        if score_choice == "1":
            points = 1
        elif score_choice == "2":
            points = 2
        elif score_choice == "3":
            points = 3
        else:
            print("Invalid basketball scoring option.")

        if team_choice == "home":
            home_score += points
        elif team_choice == "away":
            away_score += points
        else:
            print("Invalid team choice.")

    # -------------------------------
    # FOOTBALL SCORING
    # -------------------------------
    elif sport_choice == "2":
        print()
        print("======== FOOTBALL MENU ========")
        print("1. Touchdown = 6 points")
        print("2. Extra Point = 1 point")
        print("3. Two-Point Conversion = 2 points")
        print("4. Field Goal = 3 points")
        print("5. Safety = 2 points")

        score_choice = input("Choose scoring play: ")
        team_choice = input("Who scored? home/away: ")

        points = 0

        if score_choice == "1":
            points = 6
        elif score_choice == "2":
            points = 1
        elif score_choice == "3":
            points = 2
        elif score_choice == "4":
            points = 3
        elif score_choice == "5":
            points = 2
        else:
            print("Invalid football scoring option.")

        if team_choice == "home":
            home_score += points
        elif team_choice == "away":
            away_score += points
        else:
            print("Invalid team choice.")

    # -------------------------------
    # HOCKEY SCORING
    # -------------------------------
    elif sport_choice == "3":
        print()
        print("======== HOCKEY MENU ========")
        print("1. Goal = 1 point")

        score_choice = input("Choose scoring play: ")
        team_choice = input("Who scored? home/away: ")

        points = 0

        if score_choice == "1":
            points = 1
        else:
            print("Invalid hockey scoring option.")

        if team_choice == "home":
            home_score += points
        elif team_choice == "away":
            away_score += points
        else:
            print("Invalid team choice.")

    # -------------------------------
    # VIEW SCOREBOARD
    # -------------------------------
    elif sport_choice == "4":
        print()
        print("======== CURRENT SCOREBOARD ========")
        print(home_team, ":", home_score)
        print(away_team, ":", away_score)

        if home_score > away_score:
            print(home_team, "is winning.")
        elif away_score > home_score:
            print(away_team, "is winning.")
        else:
            print("The game is tied.")

    # -------------------------------
    # END GAME
    # -------------------------------
    elif sport_choice == "5":
        game_running = False

        print()
        print("======== FINAL SCORE ========")
        print(home_team, ":", home_score)
        print(away_team, ":", away_score)

        if home_score > away_score:
            print(home_team, "WINS!")
        elif away_score > home_score:
            print(away_team, "WINS!")
        else:
            print("FINAL RESULT: TIE GAME!")

        print()
        print("Scoreboard closed.")

    else:
        print("Invalid menu option. Choose 1-5.")
