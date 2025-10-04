import time
from itertools import cycle
from colorama import init, Fore, Style

# Inicializa o colorama
init(autoreset=True)

colors = cycle([
    Fore.RED, Fore.YELLOW,
    Fore.GREEN, Fore.CYAN,
    Fore.BLUE, Fore.MAGENTA
])

length = 50

for i in range(length + 1):
    bar = "".join(next(colors) + "█" for _ in range(i))
    print(f"\r{bar:<50}", end="")
    time.sleep(0.1)

print("\nDone!")
input()
