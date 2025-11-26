import pygame
import random
import time
import sys

pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PY-SORTS - Dempsey Newton")

font = pygame.font.SysFont("Arial", 28)

LIST_SIZE = 5000

# Have to change the recursion depth limit to the LIST_SIZE + 1 so that selection sort works
sys.setrecursionlimit(LIST_SIZE+1)

def bubble_sort(arr):
    swapped = True # track if any swaps were made
    while swapped:
        swapped = False # reset at the start of each pass
        for i in range(1, len(arr) - 1):
            if arr[i] > arr[i + 1]:
                # swap the two numbers
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True # mark 'swapped' as true (we need another pass)
    return arr

def insertion_sort(arr):
    # Loop over the array starting from the second element (index 1)
    for i in range(1, len(arr)):
        key = arr[i] # Store the current element as 'key'
        j = i - 1 # Start comparing with the element just before 'key'

        # Move elements of arr[0..i-1] that are greater than 'key' one position ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j] # Shift element to the right
            j -= 1 # Move to the next element on the left

        # Place the 'key' element in its correct position
        arr[j + 1] = key

    return arr


def selection_sort(arr, start=0):
    # If we have reached end of list return
    if start >= len(arr) - 1:
        return arr

    # Keep track of the min number and the index of it
    min_num = arr[start]
    min_idx = start

    # Find the minimum number
    for i in range(start, len(arr)):
        if arr[i] < min_num:
            min_num = arr[i]
            min_idx = i

    # Swap the minimum number with the 'start' of the list
    arr[min_idx], arr[start] = arr[start], arr[min_idx]

    # Move the 'boundary' of the sorted selection forward, and repeat
    return selection_sort(arr, start+1)

class Button:
    def __init__(self, text, x, y):
        self.text = text
        self.rect = pygame.Rect(x, y, 200, 50)
        self.disabled = False

    def draw(self):
        colour = (120, 120, 120) if self.disabled else (50, 150, 255)
        pygame.draw.rect(screen, colour, self.rect, border_radius=8)
        txt_colour = (200, 200, 200) if self.disabled else (255, 255, 255)
        txt = font.render(self.text, True, txt_colour)
        screen.blit(txt, (self.rect.x + 20, self.rect.y + 10))

    def clicked(self, pos):
        return not self.disabled and self.rect.collidepoint(pos)


buttons = [
    Button("Bubble Sort", 50, 80),
    Button("Insertion Sort", 50, 150),
    Button("Selection Sort", 50, 220)
]

message = ""
sorting = False
running = True
while running:
    screen.fill((30, 30, 30))

    # Title showing number of items
    title = font.render(f"{LIST_SIZE} items", True, (255, 255, 255))
    screen.blit(title, (50, 20))

    # Draw buttons
    for button in buttons:
        button.draw()

    # Display message
    msg_surface = font.render(message, True, (255, 255, 0))
    screen.blit(msg_surface, (50, 310))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not sorting:
            pos = pygame.mouse.get_pos()
            for button in buttons:
                if button.clicked(pos):
                    # disable all buttons
                    for btn in buttons:
                        btn.disabled = True

                    # draw disabled buttons and refresh display immediately
                    screen.fill((30, 30, 30))
                    for btn in buttons:
                        btn.draw()
                    msg_surface = font.render("Sorting...", True, (255, 255, 0))
                    screen.blit(msg_surface, (50, 310))
                    pygame.display.update()  # force update before blocking sort

                    sorting = True  # mark sorting as active

                    arr = [random.randint(1, 5000) for _ in range(LIST_SIZE)]

                    start = time.perf_counter()

                    if button.text == "Bubble Sort":
                        bubble_sort(arr)
                    elif button.text == "Insertion Sort":
                        insertion_sort(arr)
                    elif button.text == "Selection Sort":
                        selection_sort(arr)

                    end = time.perf_counter()

                    message = f"{button.text} took {end - start:.4f} seconds"

                    for btn in buttons:
                        btn.disabled = False
                    sorting = False

    pygame.display.update()

pygame.quit()
