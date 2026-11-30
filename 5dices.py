import random
import time

# Während der Entwicklung empfielt es sich, immer den gleichen Seed zu verwenden,
# dadurch erhalten Sie immer gleiche Zufallswerte.
random.seed("Immer die gleichen Zufallswerte!")

# Im produktiven Betrieb, sollten immer unterschiedliche Zufallszahlen verwendet werdne,
# daher eignet sich die Uhrzeit zum Programmstart.
#random.seed(time.time())

for i in range(20):
    dice_1 = random.randint(1, 6)
    dice_2 = random.randint(1, 6)
    dice_3 = random.randint(1, 6)
    dice_4 = random.randint(1, 6)
    dice_5 = random.randint(1, 6)

    sum = dice_1 + dice_2 + dice_3 + dice_4 + dice_5

    print(dice_1, dice_2, dice_3, dice_4, dice_5, " Summe:", sum)