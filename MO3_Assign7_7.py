#  Payton Sales
#  4 / 4 / 2026
#  
#  Module 3 Programming Assignment - Lists and Functions
#  Things to Do 7.7

# List elements
things = ["mozzarella", "cinderella", "salmonella"]

# Set index[1] to have a capitalized letter
# Set index[0] to have all uppercase letters
things[1] = things[1].capitalize()
things[0] = things[0].upper()

# Delete index[2] from list of elements
del things[2]

print(things)