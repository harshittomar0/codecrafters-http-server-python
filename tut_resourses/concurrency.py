import threading
import time

# from tkinter import N

def handle(name):
    time.sleep(0.1)
    print(f"Handling: {name}")
    return

def main():
    t1 = threading.Thread(target=handle,args=("harshit",))
    t2 = threading.Thread(target=handle,args=("harsh",))
    t3 = threading.Thread(target=handle,args=("harshita",))

    t1.start()
    t2.start()
    t3.start()

main()