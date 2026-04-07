#  Payton Sales
#  4 / 4 / 2026
#  
#  Module 3 Programming Assignment - Lists and Functions
#  Things to Do 9.2

# Define get_odds() generator function with range of 10
def get_odds():
    for number in range(10):
        if number % 2 != 0:
            yield number

# Set initial count = 0
count = 0

# Create odd variable to pull odds within range(10)
for odd in get_odds():
    count += 1

    # Break and return 3rd value
    if count == 3:
        print(odd)
        break