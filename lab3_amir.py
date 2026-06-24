# Amir Easley | Lab 3 | Intro to Python 

# Ticket 1
username = "zen"
# PREDICT: 6
print(len(username))
# it counted all the characters

# Ticket 2
print(username[0])
print(username[len(username) - 1])
# PREDICT: z and n
# the last index len(username) is minus 1 so it will print the last character of the string.

# Ticket 3
print("Welcome to Loop, @" + username + "!")
print(f"Welcome to Loop, @{username}!")
# PREDICT: yes both will print the same thing
# the first one felt easier cause i did it before

# Ticket 4
# PREDICT: it will break cause you cannot assign a new value to a string
username[0] = "X"  # run this, it breaks on purpose
