songs = []
playlist_limit = 120 * 60

while True:
    print("\n1. Add song")
    print("2. Show songs")
    print("3. Search song")
    print("4. Sort songs by name")
    print("5. Show playlist time")
    print("6. Exit")

    choice = input("Choose: ")

    match choice:
        case "1":
            name = input("Song name: ")
            artist = input("Singer: ")

            try:
                minutes = int(input("Duration in minutes: "))
                seconds = int(input("Extra seconds: "))

                if minutes < 0 or seconds < 0 or seconds >= 60:
                    print("Invalid duration.")
                    continue

                duration = minutes * 60 + seconds
                current_time = sum(song["duration"] for song in songs)

                if current_time + duration > playlist_limit:
                    print("The playlist time limit is 120 minutes.")
                else:
                    songs.append({
                        "name": name,
                        "artist": artist,
                        "duration": duration
                    })
                    print("Song added.")
            except ValueError:
                print("Enter a valid duration.")

        case "2":
            if not songs:
                print("The list is empty.")
            else:
                for number, song in enumerate(songs, start=1):
                    minutes = song["duration"] // 60
                    seconds = song["duration"] % 60
                    print(
                        f"{number}. {song['name']} - {song['artist']} "
                        f"({minutes}:{seconds:02d})"
                    )

        case "3":
            search_name = input("Enter song name: ").lower()
            found = False

            for song in songs:
                if search_name in song["name"].lower():
                    print(song["name"], "-", song["artist"])
                    found = True

            if not found:
                print("Song not found.")

        case "4":
            songs.sort(key=lambda song: song["name"].lower())
            print("Songs sorted.")

        case "5":
            total = sum(song["duration"] for song in songs)
            print(f"Playlist time: {total // 60} minutes and {total % 60} seconds")

        case "6":
            print("Goodbye.")
            break

        case _:
            print("Invalid choice.")
