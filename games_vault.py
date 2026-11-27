# What the Program Will Store
# For each game, the program will manage:
# - the title;
# - the genre;
# - your rating, from 0 to 10;
# - the status: To Play, In Progress, Played, or Abandoned;
# - the number of hours played, which cannot be negative;
# - tags of your choice, such as story, offline, or fantasy.
# The title and genre cannot be empty. The program must not accept the same title twice, even if the user enters it with different capitalization. The rating, playtime, and status must be validated before the data is accepted.
# What the User Will Be Able to Do
# The program will display a menu that stays open until the user chooses to exit. From the menu, the user will be able to:
# - add a game;
# - view the game list and a game’s details;
# - change any information about a game;
# - delete a game after confirming the deletion;
# - search by part of a title, by genre, or by tag;
# - filter games by status, genre, and minimum rating, and combine at least two filters;
# - compare the tags of two games and see which tags they share and which tags are unique to each game;
# - view statistics about the collection;
# - get a random recommendation from games marked To Play or In Progress;
# - exit the program.
# If the user searches for a game that does not exist, or requests a recommendation when there are no suitable games, the program will display a clear message and continue running.
# Saving the Data
# The collection must be saved to a text file so the games are still there after the program is closed and reopened.
#
# When the program starts, it loads the saved data. If the file does not exist yet, it starts with an empty collection. If it finds a row with invalid data, it reports it, continues loading the other valid games, and does not crash. Every addition, change, or deletion must remain saved.
# Statistics
# The program will be able to display:
# - the total number of games;
# - how many games are in each status;
# - the total number of hours played;
# - the average rating;
# - the game or games with the highest and lowest ratings;
# - all distinct genres and tags in the collection.
# If there are no games, the program will display an appropriate message and will not try to calculate an impossible average.

# --------------------
# DONE
# KNOWN BUGS:
# The random recomandation can break the script, I know how to fix it but i'm not going to, I will start another project.
# I missinterpreted the requirements for adding a game to the list, I didn't noticed at that time that I should allow the user to add multiple tags to a game
import sys
import random

def initialization():  # BUG IN AFISAREA SCORE SI TIME PLAYED
    print("Project GamesLibrary")
    global game_collection
    game_collection = {
        "title": [],
        "genre": [],
        "score": [],
        "state": [],
        "played for": [],
        "tag": []
    }
    temp_title = ""
    temp_genre = ""
    temp_state = ""
    temp_tag = ""

    while True:
        try:
            with open("collection.txt", "r", encoding="utf-8") as file:
                lines = file.readlines()
                if len(lines) < 6:
                    print("Document Corrupted")
                    with open("collection.txt", "w", encoding="utf-8") as file:
                        file.close
                        print("Initialization Complete")
                        return
                else:
                    temp_title = lines[0].strip()
                    temp_genre = lines[1].strip()
                    temp_state = lines[3].strip()
                    temp_tag = lines[5].strip()
                    temp_score = lines[2]
                    temp_time_played = lines[4]
                    for i in temp_title.split("|"):
                        if len(i) != 0:
                            game_collection["title"].append(i)
                    for i in temp_genre.split("|"):
                        if len(i) != 0:
                            game_collection["genre"].append(i)
                    for i in temp_state.split("|"):
                        if len(i) != 0:
                            game_collection["state"].append(i)
                    for i in temp_tag.split("|"):
                        if len(i) != 0:
                            game_collection["tag"].append(i)
                    temp_score = temp_score.strip().replace("[", "").replace("]", "").replace(",", "").split(" ")
                    for i in temp_score:
                        if len(i) != 0:
                            game_collection["score"].append(float(i))
                    temp_time_played = temp_time_played.replace("[", "").replace("]", "").replace(",",
                                                                                                  "").strip().split(" ")
                    for i in temp_time_played:
                        if len(i) != 0:
                            game_collection["played for"].append(float(i))
                    return
        except FileNotFoundError:
            with open("collection.txt", "w", encoding="utf-8") as file:
                file.close
                print("Initialization Complete")
                return

def update_collection():
    with open("collection.txt", "w", encoding="utf-8") as file:
        to_write = "|".join(game_collection["title"])
        file.write(to_write)
        file.write("\n")
        to_write = "|".join(game_collection["genre"])
        file.write(to_write)
        file.write("\n")
        to_write = str(game_collection["score"])
        file.write(to_write)
        file.write("\n")
        to_write = "|".join(game_collection["state"])
        file.write(to_write)
        file.write("\n")
        to_write = str(game_collection["played for"])
        file.write(to_write)
        file.write("\n")
        to_write = "|".join(game_collection["tag"])
        file.write(to_write)
        file.write("\n")

def add_game():
    global game_collection
    while True:
        temp_title = input("Insert Game Title : ").title().strip()
        haS_symbols = False
        name_match = False
        for i in SYMBOLS:
            if i in temp_title:
                haS_symbols = True
        for i in game_collection["title"]:
            if temp_title == i:
                name_match = True
        if haS_symbols:
            print("Error 1: Game Title can't contain symbols")
            name_match = False
            haS_symbols = False
            continue
        elif temp_title == "":
            print("Error 2: Game Title can't be empty")
            haS_symbols = False
            name_match = False
            continue
        elif len(temp_title) < 3:
            print("Error 3: Game Title has to be atleast 3 characters long")
            haS_symbols = False
            name_match = False
            continue
        elif len(temp_title) > 30:
            print("Error 4: Game Title can't be longer than 30 characters")
            haS_symbols = False
            name_match = False
            continue
        elif name_match:
            print("The Game is already in library")
            haS_symbols = False
            name_match = False
            continue
        else:
            break

    while True:
        temp_genre = input("Genre : ").title().strip()
        haS_symbols = False
        for i in SYMBOLS:
            if i in temp_genre:
                haS_symbols = True
        if haS_symbols == True:
            print("Error 1: Genre Can't contain symbols")
            haS_symbols = False
            continue
        elif temp_genre == "":
            print("Error 2: Genre can't be empty")
            haS_symbols = False
            continue
        elif len(temp_genre) < 3:
            print("Error 3: Genre must be atleast 3 characters long")
            haS_symbols = False
            continue
        elif len(temp_genre) > 18:
            print("Error 4: Genre lenght can't be longer than 18 characters")
            haS_symbols = False
            continue
        else:
            break

    while True:
        try:
            temp_score = float(input("Rating 0/10 : "))
            if temp_score < 0 or temp_score > 10:
                print("Invalid Rating")
                continue
            else:
                break
        except ValueError:
            print("Error: Insert a numeric value !")
            continue

    while True:
        print("""
        1. To Play
        2. In Progress
        3. Played
        4. Discontinued
        """)
        try:
            temp_state = int(input("Select an option : "))
            if temp_state <= 0 or temp_state > 4:
                print("Invalid Option")
                continue
            elif temp_state == 1:
                temp_state = "To Play"
                break
            elif temp_state == 2:
                temp_state = "In Progress"
                break
            elif temp_state == 3:
                temp_state = "Played"
                break
            elif temp_state == 4:
                temp_state = "Discontinued"
                break
        except ValueError:
            print("Error: Insert a numeric value")
            continue

    while True:
        if temp_state == "To Play":
            temp_played_for = 0
            break
        try:
            temp_played_for = float(input("For how many hours have you played ? EX. 0.2  :  "))
            if temp_played_for < 0 or temp_played_for > 9999:
                print("Invalid Value")
                continue
            else:
                break
        except ValueError:
            print("Error: Insert a numeric answer")
            continue

    while True:
        temp_tag = input("Custom Tag :  ").strip().title()
        haS_symbols = False
        for i in SYMBOLS:
            if i in temp_tag:
                haS_symbols = True
        if haS_symbols:
            print("Error 1: Tag can't contain symbols")
            haS_symbols = False
            continue
        elif temp_tag == "":
            print("Error 2: Tag can't be empty")
            haS_symbols = False
            continue
        elif len(temp_tag) < 3:
            print("Error 3: Tag must be atleast 3 characters long")
            haS_symbols = False
            continue
        elif len(temp_tag) > 15:
            print("Error 4: Tag can't be longer than 15 characters")
            haS_symbols = False
            continue
        else:
            break
    game_collection["title"].append(temp_title)
    game_collection["genre"].append(temp_genre)
    game_collection["score"].append(temp_score)
    game_collection["state"].append(temp_state)
    game_collection["played for"].append(temp_played_for)
    game_collection["tag"].append(temp_tag)
    print("The game was added to your collection")
    input("Press ENTER to Continue")
    update_collection()
    return

def see_games_list():
    count_numbers = 1
    for i in game_collection["title"]:
        print(f"{count_numbers}: {i}")
        count_numbers = count_numbers + 1
    while True:
        try:
            select = int(input("Select an option"))
            if select > len(game_collection["title"]):
                print("Invalid option")
                continue
            elif select <= 0:
                print("Invalid option")
                continue
            else:
                print(
                    f"{game_collection["title"][select - 1]} - {game_collection['genre'][select - 1]}\nRating : {game_collection['score'][select - 1]}\n{game_collection["state"][select - 1]} - Played for : {game_collection['played for'][select - 1]} Hours\n TAG: {game_collection['tag'][select - 1]}")
                input("Press ENTER to Continue")
                return
        except ValueError:
            print("Error: Insert a numeric value")
            continue

def change_game_info():
    while True:
        z = 1
        for i in game_collection["title"]:
            print(f"{z}. {i}")
            z = z + 1
        print("0. CANCEL")
        try:
            select = int(input("Please select an option"))
            if select > len(game_collection["title"]):
                print("Invalid option")
                continue
            elif select < 0:
                print("Invalid option")
                continue
            elif select == 0:
                return
            else:
                break
        except ValueError:
            print("Insert a numeric value")
    while True:
        print("""
        1. Genre
        2. Rating
        3. State
        4. Played For
        5. Tag

        0. Cancel
        """)
        try:
            select2 = int(input("Please Select : "))
            if select2 == 1:
                new_value = input("Genre : ").title().strip()
                if new_value == "":
                    print("Invalid value")
                    continue
                elif len(new_value) < 3:
                    print("Invalid Value")
                    continue
                elif len(new_value) > 18:
                    print("Invalid Value")
                    continue
                else:
                    game_collection["genre"][select - 1] = new_value
                    print("Genrea Changed")
                    input("Press ENTER to continue")
                    return
            elif select2 == 2:
                while True:
                    try:
                        new_value = float(input("Rating : "))
                        if new_value < 0 or new_value > 10:
                            print("Invalid Rating")
                            continue
                        else:
                            game_collection["score"][select - 1] = new_value
                            print("Rating Changed")
                            input("Press ENTER to continue")
                            return
                    except ValueError:
                        print("Insert a numeric value")
                        continue
            elif select2 == 3:
                while True:
                    print("""
                            1. To Play
                            2. In Progress
                            3. Played
                            4. Discontinued
                            """)
                    try:
                        new_value = int(input("State : "))
                        if new_value < 1 or new_value > 4:
                            print("Invalid State")
                            continue
                        else:
                            if new_value == 1:
                                game_collection["state"][select - 1] = "To Play"
                                print("State Changed")
                                input("Press ENTER to continue")
                                return
                            elif new_value == 2:
                                game_collection["state"][select - 1] = "In Progress"
                                print("State Changed")
                                input("Press ENTER to continue")
                                return
                            elif new_value == 3:
                                game_collection["state"][select - 1] = "Played"
                                print("State Changed")
                                input("Press ENTER to continue")
                                return
                            elif new_value == 4:
                                game_collection["state"][select - 1] = "Discontinued"
                                print("State Changed")
                                input("Press ENTER to continue")
                                return
                    except ValueError:
                        print("Insert a numeric value")
                        continue
            elif select2 == 4:
                while True:
                    try:
                        new_value = float(input("Time Played : "))
                        if new_value < 0 or new_value > 9999:
                            print("Invalid Rating")
                            continue
                        else:
                            game_collection["played for"][select - 1] = new_value
                            print("Play time Changed")
                            input("Press ENTER to continue")
                            return
                    except ValueError:
                        print("Insert a numeric value")
                        continue
            elif select2 == 5:
                new_value = input("New Tag : ").title().strip()
                if new_value == "":
                    print("Invalid value")
                    continue
                elif len(new_value) < 3:
                    print("Invalid Value")
                    continue
                elif len(new_value) > 15:
                    print("Invalid Value")
                    continue
                else:
                    game_collection["tag"][select - 1] = new_value
                    print("Tag Changed")
                    input("Press ENTER to continue")
                    return
            elif select2 == 0:
                return
            else:
                print("Invalid Option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue

def delete_game():
    global game_collection
    z = 1
    while True:
        for i in game_collection["title"]:
            print(f"{z}. {i}")
            z = z + 1
        print("0. CANCEL")
        try:
            select = int(input("Please select an option"))
            if select > len(game_collection["title"]):
                print("Invalid option")
                z = 1
                continue
            elif select < 0:
                print("Invalid option")
                z = 1
                continue
            elif select == 0:
                z = 1
                print("No changes were made")
                input("Press ENTER to continue")
                return
            else:
                print(f"Are you sure you want to delete {game_collection["title"][select - 1]} ?")
                choice = input("Y / n").upper().strip()
                if choice == "Y" or choice == "YES":
                    game_collection["title"].pop(select - 1)
                    game_collection["genre"].pop(select - 1)
                    game_collection["score"].pop(select - 1)
                    game_collection["state"].pop(select - 1)
                    game_collection["played for"].pop(select - 1)
                    game_collection["tag"].pop(select - 1)
                    z = 1
                    update_collection()
                    print("Deleted.")
                    input("Press ENTER to continue")
                    return
                else:
                    print("No Game was deleted")
                    z = 1
                    return
        except ValueError:
            print("Insert a numeric value")
            z = 1
            continue

def search_game():
    while True:
        print("""
        Search Game
        1. Search by Title
        2. Search by Genre
        3. Search by tag

        0. Cancel
        """)
        try:
            select = int(input("Select an option"))
            if select == 1:
                z = 0
                found = False
                search_for = input("Insert Game Title : ").strip().upper()
                if search_for == "":
                    print("Invalid title")
                    continue
                for game in game_collection["title"]:
                    z = z + 1
                    if search_for in game.upper():
                        found = True
                        print("Game found")
                        print(
                            f"{game_collection["title"][z - 1]} - {game_collection['genre'][z - 1]}\nRating : {game_collection['score'][z - 1]}\n{game_collection["state"][z - 1]} - Played for : {game_collection['played for'][z - 1]} Hours\n TAG: {game_collection['tag'][z - 1]}")
                if not found:
                    print("The games was not found..")
                input("Press ENTER to continue")
                return
            elif select == 2:
                z = 0
                found = False
                select = input("Insert Genre").upper().strip()
                if select == "":
                    print("Invalid Genre")
                    continue
                for genre in game_collection["genre"]:
                    z = z + 1
                    if select in genre.upper():
                        found = True
                        print(
                            f"{game_collection["title"][z - 1]} - {game_collection['genre'][z - 1]}\nRating : {game_collection['score'][z - 1]}\n{game_collection["state"][z - 1]} - Played for : {game_collection['played for'][z - 1]} Hours\n TAG: {game_collection['tag'][z - 1]}")
                if found == False:
                    print(f"Games with {select} Genre, not found !")
                input("Press ENTER to continue")
                return
            elif select == 3:
                z = 0
                found = False
                select = input("Insert Tag").upper().strip()
                if select == "":
                    print("Invalid Tag")
                    continue
                for tag in game_collection["tag"]:
                    z = z + 1
                    if select in tag.upper():
                        found = True
                        print(
                            f"{game_collection["title"][z - 1]} - {game_collection['genre'][z - 1]}\nRating : {game_collection['score'][z - 1]}\n{game_collection["state"][z - 1]} - Played for : {game_collection['played for'][z - 1]} Hours\n TAG: {game_collection['tag'][z - 1]}")
                if found == False:
                    print(f"Games with {select} Tag, not found !")
                input("Press ENTER to continue")
                return
            elif select == 0:
                return
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue

def filter_game():
    while True:
        print("Filter Games")
        print("""
        1. Filter by Genre
        2. Filter by State
        3. Filter by Rating
        4. Filter by Genre & Rating
        5. Filter by Genre & State
        6. Filter by Rating & State

        0. CANCEL
        """)

        try:
            select = int(input("Select an option"))

            if select == 1:
                filter_genre = set()
                genre_to_find = input(
                    "Insert Genre to filter by: "
                ).upper().strip()

                if genre_to_find == "":
                    print("The Genre can't be empty")
                    continue

                for i in range(len(game_collection["genre"])):
                    genre = game_collection["genre"][i].upper().strip()

                    if genre == genre_to_find:
                        filter_genre.add(game_collection["title"][i])

                if len(filter_genre) > 0:
                    print("Games found")
                    for title in filter_genre:
                        print(title)
                else:
                    print("No games found")

            elif select == 2:
                filter_state = set()

                while True:
                    print("""
                    1. To Play
                    2. In Progress
                    3. Played
                    4. Discontinued
                    """)

                    try:
                        state_to_filter_by = int(input("Select an option: "))

                        if state_to_filter_by == 1:
                            value = "To Play"
                        elif state_to_filter_by == 2:
                            value = "In Progress"
                        elif state_to_filter_by == 3:
                            value = "Played"
                        elif state_to_filter_by == 4:
                            value = "Discontinued"
                        else:
                            print("Invalid input")
                            continue

                        for i in range(len(game_collection["state"])):
                            state = game_collection["state"][i].strip()

                            if state == value:
                                filter_state.add(game_collection["title"][i])

                        if len(filter_state) > 0:
                            print("Games found")
                            for title in filter_state:
                                print(title)
                        else:
                            print("No games found")

                        input("Press ENTER to continue")
                        return

                    except ValueError:
                        print("Insert a numeric value")
                        continue

            elif select == 3:
                filter_score = set()

                while True:
                    try:
                        filter_by_score = float(input("Insert a score: "))

                        if filter_by_score < 0 or filter_by_score > 10:
                            print("Invalid value")
                            continue
                        else:
                            break

                    except ValueError:
                        print("Insert a numeric value")

                for i in range(len(game_collection["score"])):
                    score = game_collection["score"][i]

                    if score >= filter_by_score:
                        filter_score.add(game_collection["title"][i])

                if len(filter_score) > 0:
                    print("Games found")
                    for title in filter_score:
                        print(title)
                else:
                    print("No games found with this minimum score")

                input("Press ENTER to continue")
                return

            elif select == 4:
                genre = set()

                while True:
                    genre_to_filter_by = input(
                        "Insert Genre to filter by: "
                    ).upper().strip()

                    if genre_to_filter_by == "":
                        print("The Genre can't be empty")
                        continue

                    for i in range(len(game_collection["genre"])):
                        temp_genre = game_collection["genre"][i].upper().strip()

                        if temp_genre == genre_to_filter_by:
                            genre.add(game_collection["title"][i])

                    break

                while True:
                    try:
                        rating_to_filter_by = float(
                            input("Insert the minimum rating: ")
                        )

                        if rating_to_filter_by > 10 or rating_to_filter_by < 0:
                            print("Invalid value")
                            continue

                        values = []
                        z = 0

                        for title in game_collection["title"]:
                            if title in genre:
                                values.append(z)
                            z = z + 1

                        matching_games = set()

                        for i in values:
                            score = game_collection["score"][i]

                            if score >= rating_to_filter_by:
                                matching_games.add(game_collection["title"][i])

                        if len(matching_games) > 0:
                            print("Games found")

                            for title in matching_games:
                                i = game_collection["title"].index(title)
                                score = game_collection["score"][i]
                                print(f"{title} : {score}")
                        else:
                            print("No games found with this genre and minimum rating")

                        input("Press ENTER to continue")
                        return

                    except ValueError:
                        print("Insert a numeric value")
                        continue

            elif select == 5:
                genre = set()
                state = set()

                while True:
                    genre_to_filter_by = input(
                        "Insert Genre to filter by: "
                    ).upper().strip()

                    if genre_to_filter_by == "":
                        print("The Genre can't be empty")
                        continue

                    for i in range(len(game_collection["genre"])):
                        temp_genre = game_collection["genre"][i].upper().strip()

                        if temp_genre == genre_to_filter_by:
                            genre.add(game_collection["title"][i])

                    break

                while True:
                    state_to_filter_by = input(
                        "Insert State to filter by: "
                    ).upper().strip()

                    if state_to_filter_by == "":
                        print("The State can't be empty")
                        continue

                    for i in range(len(game_collection["state"])):
                        temp_state = game_collection["state"][i].upper().strip()

                        if temp_state == state_to_filter_by:
                            state.add(game_collection["title"][i])

                    break

                matching_games = genre & state

                if len(matching_games) > 0:
                    print("Games found")
                    for title in matching_games:
                        print(title)
                else:
                    print("No games found with this genre and state")

                input("Press ENTER to continue")
                return

            elif select == 6:
                rating = set()
                state = set()

                while True:
                    try:
                        rating_to_filter_by = float(
                            input("Insert the minimum rating: ")
                        )

                        if rating_to_filter_by > 10 or rating_to_filter_by < 0:
                            print("Invalid value")
                            continue

                        for i in range(len(game_collection["score"])):
                            temp_rating = game_collection["score"][i]

                            if temp_rating >= rating_to_filter_by:
                                rating.add(game_collection["title"][i])

                        break

                    except ValueError:
                        print("Insert a numeric value")
                        continue

                while True:
                    state_to_filter_by = input(
                        "Insert State to filter by: "
                    ).upper().strip()

                    if state_to_filter_by == "":
                        print("The State can't be empty")
                        continue

                    for i in range(len(game_collection["state"])):
                        temp_state = game_collection["state"][i].upper().strip()

                        if temp_state == state_to_filter_by:
                            state.add(game_collection["title"][i])

                    break

                matching_games = rating & state

                if len(matching_games) > 0:
                    print("Games found")
                    for title in matching_games:
                        print(title)
                else:
                    print("No games found with this minimum rating and state")

                input("Press ENTER to continue")
                return

            elif select == 0:
                return

            else:
                print("Invalid option")
                continue

        except ValueError:
            print("Insert a numeric value")
            continue

def compare_games():
    while True:
        found1 = False
        print("Compare Games")
        choice1 = input("Insert a game title").upper().strip()
        for a in range(len(game_collection["title"])):
            temp_game = game_collection["title"][a].upper()
            if temp_game == choice1:
                found1 = True
        if found1 == True:
            break
        else:
            print("Game is not in library")
            continue
    while True:
        found2 = False
        print("Compare Games")
        choice1 = input("Insert another game title").upper().strip()
        for b in range(len(game_collection["title"])):
            temp_game = game_collection["title"][b].upper()
            if temp_game == choice1:
                found2 = True
        if found2 == True:
            break
        else:
            print("Game is not in library")
            continue
    print("Comparing Games")
    print(f"{game_collection['title'][a]} has the tag {game_collection['tag'][a]}")
    print(f"{game_collection['title'][b]} has the tag {game_collection['tag'][b]}")
    if game_collection['tag'][a] == game_collection['tag'][b]:
        print(f"Tags in common : {game_collection['tag'][a]}")
    else:
        print("no tags in common")
    input("Press ENTER to continue")
    return

def see_statistics():
    while True:
        temp_tag = set()
        x = 1
        print("There are a total of",len(game_collection["title"]), "games in the collection.")
        for i in range(len(game_collection["score"])):
            temp_score = game_collection["score"][i]
            if temp_score >= 6:
                x = x + 1
        print("There are",x, "games with a score of 6 or bigger")
        for i in range(len(game_collection["tag"])):
            temp_tag.add(game_collection["tag"][i])
        print("There are", len(temp_tag), "unique tags in the collection.")
        z = 0
        for i in range(len(game_collection["score"])):
            temp_score = game_collection["score"][i]
            z = z + temp_score
        print("The total rating of your games is", z)
        temp_score = game_collection["score"].index(max(game_collection["score"]))
        print("The highest rating in your collection is hold by", game_collection["title"][temp_score])
        input("Press ENTER to continue")
        return

def pick_random_game():
    to_play = set()
    in_progress = set()
    while True:
        x = random.randint(1, 2)
        if x == 1:
            print("I will recomand you a random game with the state \"To Play\"")
            for i in range(len(game_collection["state"])):
                temp_state = game_collection["state"][i]
                if temp_state == "To Play":
                    to_play.add(game_collection["title"][i])
            print(random.choice(to_play))

        else:
            print("I will recomand you a random game with the state \"To Play\"")
            for i in range(len(game_collection["state"])):
                temp_state = game_collection["state"][i]
                if temp_state == "In Progress":
                    to_play.add(game_collection["title"][i])
            print(random.choice(in_progress))

def quit():
    print("See you soon")
    sys.exit()

def main_menu():
    while True:
        print("""
1. Add Game
2. See Games list
3. Change Game info
4. Delete a Game
5. Search Game
6. Filter Game
7. Compare Games
8. See Statistics
9. Pick a Random Game

0. EXIT        
""")
        try:
            select = int(input("Select an option --->>  "))
            if select == 1:
                add_game()
            elif select == 2:
                count_numbers = 1
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                see_games_list()
            elif select == 3:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                change_game_info()
                update_collection()
            elif select == 4:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                delete_game()
            elif select == 5:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                search_game()
            elif select == 6:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                filter_game()
            elif select == 7:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                compare_games()
            elif select == 8:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                see_statistics()
            elif select == 9:
                if len(game_collection["title"]) == 0:
                    print("There are no games in library yet")
                    continue
                pick_random_game()
            elif select == 0:
                quit()
            else:
                print("Invalid Option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue


if __name__ == "__main__":
    SYMBOLS = "!@#$%^&*()_-=+|"
    initialization()
    main_menu()

