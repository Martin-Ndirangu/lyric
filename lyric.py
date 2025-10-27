import time
import sys

def print_lyrics():
    lyrics = [
        "maybe it's 6:45",
        "maybe i'm barely alive",
        "maybe you've taken my shit for the last time, yeah",
        "maybe i know that i'm drunk",
        "maybe i know that you're the one",
        "maybe you think it's better if you drive",
        ".........oh, 'cause girls like you run 'round with guys like me",
        "till sun down when i came through",
        "i need a girl like you,yeah"
    ]
    delays = [0.7,0.2,0.5,0.5,0.5,1.1,0.5,0.5,0.3]

    print("girls like you:\n")
    time.sleep(1.2)


    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)
        print()
        time.sleep(delays[i])  

print_lyrics()                  

