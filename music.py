import sys
import time 
from threading import Thread, Lock

lock = Lock()

def animate_text(text, delay=0.05):
    """Display text character by character with delay"""
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    """Delay then animate a single lyric"""
    time.sleep(delay)
    animate_text(lyric, speed)

 #Song name:She Goes By (by KayArchonn)
 
def sing_song():
    """Main song function - timings based on actual song"""
    lyrics = [
        ("Uh, uh-uh, uhm, uh-uh, uhm", 0.02),           # Line 1: ~4s
        ("Uh, uh-uh, uhm...she goes by", 0.025),        # Line 2: ~3.75s
        ("Uh, uh-uh, uhm ", 0.02),                      # Line 3: ~3.75s
        ("Uh, uh-uh, uhm... she goes by ", 0.025),      # Line 4: ~3.6s
        ("They don't know her like I, my love, I remember ", 0.018),    # Line 5: ~4s
        ("They don't know her like I, she goes by Denver ", 0.016),     # Line 6: ~3.6s
        ("She goes by Denver", 0.035),                  # Line 7: ~3.5s (slower, key phrase)
        ("They don't know her like I, my love, I remember ", 0.018),    # Line 8: ~4s
        ("She loved when I talked that way", 0.025),    # Line 9: ~2s
        ("I'ma do it for her like no other before, before", 0.015),     # Line 10: ~3.8s (uptempo)
        ("Meant they don't know what I do", 0.02),      # Line 11: ~3.5s
        ("Yeah these other ones want to trouble", 0.02),# Line 12: ~3.5s
        ("Me, don't know me", 0.03),                    # Line 13: ~2.2s
        ("Don't know me, don't know me", 0.02),         # Line 14: ~3.5s
        ("Don't know me, don't know me, don't know me...", 0.018)  # Line 15: ~4s
    ]
    
    # Delays based on actual song timing (when each line starts)
    delays = [0.3, 3.7, 7.5, 11.3, 14.8, 18.4, 22.1, 25.9, 30.5, 33.5, 36.8, 39.8, 42.5, 44.8, 47.2]

    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()