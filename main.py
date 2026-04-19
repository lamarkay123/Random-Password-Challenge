#generating a random password with lower and upper case letters using the random module for shuffling the password
#use a random module for shuffling
import random
import string
def generate_password(length):
    #define the characters to be used in the password
    characters = string.ascii_letters + string.digits + string.punctuation
    #generate a random password
    password = ''.join(random.choice(characters) for i in range(length))
    return password
#ask the user for the length of the password
length = int(input("Enter the length of the password: "))
password = generate_password(length)
print("Generated Password:", password)
