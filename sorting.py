
import random

def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]
values = random_numbers(10)  # 10 čísel v rozsahu 0–100
print(values)  # např. [42, 7, 91, 15, 63, 8, 57, 73, 2, 100]

def selection_sort(numbers):
    numbers = numbers[:]
    for pozice_ukladani in range(len(numbers)):
        min_index = pozice_ukladani
        for pozice_prochazene in range(pozice_ukladani + 1, len(numbers)):
            # print(pozice_ukladani, pozice_prochazene)
            if numbers[pozice_prochazene] < numbers[min_index]:
                min_index = pozice_prochazene

        numbers[pozice_ukladani], numbers[min_index] = numbers[min_index], numbers[pozice_ukladani]
    return numbers

numbers = [5, 1, 4, 2, 8]
print("Puvodni seznam:", numbers)
print("Serazeny seznam:", selection_sort(numbers))



def bubbble_sort(numbers):

    numbers = numbers[:]
    for pozice_ukladani in range(len(numbers)):
        min_index = pozice_ukladani
        for pozice_prochazene in range(pozice_ukladani + 1, len(numbers)):
            # print(pozice_ukladani, pozice_prochazene)
            if numbers[pozice_prochazene] < numbers[min_index]:
                min_index = pozice_prochazene

        numbers[pozice_ukladani], numbers[min_index] = numbers[min_index], numbers[pozice_ukladani]
    return numbers


    return

