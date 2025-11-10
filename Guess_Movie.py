import random

movies = ['raaz', 'drishyam', 'tu mera hero', 'bombay velvet', 'baby']

def create_question(movie):
    temp = [' ' if char == ' ' else '*' for char in movie]
    return ''.join(temp)

def is_present(letter, movie):
    return letter in movie

def unlock(qn, movie, letter):
    result = ''
    for i in range(len(movie)):
        if movie[i] == letter or movie[i] == ' ':
            result += movie[i]
        else:
            result += qn[i]
    return result

def play():
    player1 = input("Enter Player 1 name: ")
    player2 = input("Enter Player 2 name: ")
    pp1 = 0
    pp2 = 0
    turn = 0
    willing = True

    while willing:
        if turn % 2 == 0:
            current_player = player1
            current_score = pp1
        else:
            current_player = player2
            current_score = pp2

        print(f"\n{current_player}, it's your turn!")
        picked_movie = random.choice(movies)
        qn = create_question(picked_movie)
        print("Guess the movie: ", qn)
        modified_qn = qn
        not_said = True

        while not_said:
            letter = input("Enter a letter: ").lower()

            if is_present(letter, picked_movie):
                modified_qn = unlock(modified_qn, picked_movie, letter)
                print("Updated: ", modified_qn)
                
                choice = input("Press 1 to guess the movie or 2 to guess another letter: ")
                if choice == '1':
                    guess = input("Your guess: ").lower()
                    if guess == picked_movie:
                        print("Correct!")
                        current_score += 1
                        not_said = False
                    else:
                        print("Wrong answer. Try again.")
                # No else needed here as loop continues for guessing another letter
            else:
                print(f"{letter} not found in the movie title.")

            cont = input("Press 1 to continue or 0 to quit: ")
            if cont == '0':
                willing = False
                break

        if turn % 2 == 0:
            pp1 = current_score
        else:
            pp2 = current_score

        print(f"{player1}'s score: {pp1}")
        print(f"{player2}'s score: {pp2}")
        turn += 1

    print("\nGame Over!")
    print("Final Scores:")
    print(f"{player1}: {pp1}")
    print(f"{player2}: {pp2}")
    print("Thanks for playing! 🎬")

play()
