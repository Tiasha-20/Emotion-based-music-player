# 🎵 Emotion-Based Music Player with Controls & Loop (Play/Pause/Next/Prev)

import pygame
import time

pygame.mixer.init()

print("🎧 Welcome to Emotion-Based Music Player 🎧")
emotion = input("How are you feeling today? (happy/romantic/party/relaxed): ").lower()

def music_player(playlist):

    current = 0
    paused = False

    # Function to load & play a song
    def start_song(index):
        pygame.mixer.music.load(playlist[index])
        pygame.mixer.music.play()
        print(f"\n▶ Now playing: {playlist[index]}")

    # Start first song
    start_song(current)

    print("\nControls:")
    print(" p = Pause/Resume")
    print(" n = Next")
    print(" b = Previous")
    print(" s = Stop & Exit\n")

    # MAIN LOOP (runs continuously)
    while True:
        # If song ended automatically → go to next song
        if not pygame.mixer.music.get_busy() and not paused:
            current = (current + 1) % len(playlist)   # Loop playlist
            start_song(current)

        # Check user input
        command = input("Enter command: ").lower()

        if command == 'p':   # Pause/Resume
            if paused:
                pygame.mixer.music.unpause()
                print("▶ Resumed")
                paused = False
            else:
                pygame.mixer.music.pause()
                print("⏸ Paused")
                paused = True

        elif command == 'n':  # Next song
            current = (current + 1) % len(playlist)
            start_song(current)

        elif command == 'b':  # Previous song
            current = (current - 1) % len(playlist)
            start_song(current)

        elif command == 's':  # Stop
            pygame.mixer.music.stop()
            print("⏹ Stopped. Exiting player.")
            break

        time.sleep(0.1)



# ----------------- PLAYLISTS --------------------

if emotion == "happy":
    playlist = [
        "C:\\Users\\tiash\\Downloads\\saphire.mp3",
        "C:\\Users\\tiash\\Downloads\\nainakasoor.mp3",
        "C:\\Users\\tiash\\Downloads\\prem ki naiya.mp3"
    ]

elif emotion == "romantic":
    playlist = [
       
        "C:\\Users\\tiash\\Downloads\\chaleya mp3.mp3",
        "C:\\Users\\tiash\\Downloads\\terafitoor.mp3",
        "C:\\Users\\tiash\\Downloads\\Chaudhary-320kbps.mp3"
    ]

elif emotion == "party":
    playlist = [
        
        "C:\\Users\\tiash\\Downloads\\show me the thumka.mp3",
        "C:\\Users\\tiash\\Downloads\\desi girl.mp3"
    ]

elif emotion == "relaxed":
    playlist = [
       
        "C:\\Users\\tiash\\Downloads\\saathiya.mp3",
        "C:\\Users\\tiash\\Downloads\\runaway.mp3" ,
        
    ]

else:
    print("Sorry, I don't have a song for that mood currently! but we are working and will be back soon,till then take care and feel good!!!")
    exit()

# Start looping player
music_player(playlist)
