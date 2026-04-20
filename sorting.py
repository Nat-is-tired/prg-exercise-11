
import random
import matplotlib.pyplot as plt

def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]
numbers = random_numbers(10)  # 10 čísel v rozsahu 0–100
print(numbers)  # např. [42, 7, 91, 15, 63, 8, 57, 73, 2, 100]

def selection_sort(numbers):
    plt.ion()
    plt.show()
    numbers = numbers[:]
    for pozice_ukladani in range(len(numbers)):
        min_index = pozice_ukladani
        for pozice_prochazene in range(pozice_ukladani + 1, len(numbers)):
            # print(pozice_ukladani, pozice_prochazene)
            if numbers[pozice_prochazene] < numbers[min_index]:
                min_index = pozice_prochazene

            index_highlight1 = pozice_ukladani
            index_highlight2 = pozice_prochazene
            colors = ["steelblue"] * len(numbers)
            colors[index_highlight1] = "tomato"
            colors[index_highlight2] = "tomato"
            plt.clf()
            plt.bar(range(len(numbers)), numbers, color=colors)
            plt.title("Bubble Sort")
            plt.pause(0.1)

        numbers[pozice_ukladani], numbers[min_index] = numbers[min_index], numbers[pozice_ukladani]
    plt.ioff()
    plt.show()

    return numbers

print("Puvodni seznam:", numbers)
print("Serazeny seznam:", selection_sort(numbers))


def bubble_sort(numbers):
    numbers = numbers[:]

    for serazeno_od_konce in range(len(numbers)):
        has_changed = False
        # print(serazeno_od_konce)
        for pozice_porovnani in range(0, len(numbers) - serazeno_od_konce - 1):
            if numbers[pozice_porovnani] > numbers[pozice_porovnani + 1]:
                has_changed = True
                numbers[pozice_porovnani], numbers[pozice_porovnani + 1] = numbers[pozice_porovnani + 1], numbers[pozice_porovnani]
        if not has_changed:
            break

    return numbers

print("Bubble Sort:", bubble_sort(numbers))

