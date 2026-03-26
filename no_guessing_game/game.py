import random

secret_no = random.randint(1, 100)



print(' ')
print(' ')
print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.\nYou have 5 chances to guess the correct number.")
print('----')
print("Please select the difficulty level:\n1. Easy (10 chances)\n2. Medium (5 chances)\n3. Hard (3 chances)")
print('----')
usr = input('Enter your choice: ')
print('----')

if usr == '1':
    print('Great! You have selected the Easy difficulty level.\nLet\'s start the game!')
elif usr == '2':
    print('Great! You have selected the Medium difficulty level.\nLet\'s start the game!')
elif usr == '3':
    print('Great! You have selected the Hard difficulty level.\nLet\'s start the game!')


while True:
    user_int = int(input("Give me your choice: "))

    if user_int == secret_no:
        print('Nice! You guessed the number. :)')
        break
    elif user_int > secret_no:
        print(f'WRONG! My number is less than {user_int}.')
    elif user_int < secret_no:
        print(f'WRONG! My number is greater than {user_int}.')


def user_score():
    total_score = 0

    if user_int == secret_no:
        total_score += 1
        return total_score


print(user_score())
