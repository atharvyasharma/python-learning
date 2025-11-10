import random

movies = ['raaz', 'drishyam', 'me tera hero', 'bombay velvet', 'baby']

def create_question(movie):
    n = len(movie)
    letter = list(movie)
    temp = []
    for i in range(n):
        if letter[i] == ' ':
            temp.append(' ')
        else:
            temp.append("*")
    qn = ''.join(temp)
    return qn

def is_present(letter, movie):
    c = movie.count(letter)
    return c != 0

def unlock(qn, movie, letter):
    ref = list(movie)
    qn_list = list(qn)
    temp = []
    n = len(movie)
    for i in range(n):
        if ref[i] == ' ' or ref[i] == letter:
            temp.append(ref[i])
        else:
            temp.append(qn_list[i])
    qn_new = ''.join(temp)
    return qn_new

def play():
    player1 = input("Enter your name (Player 1): ")
    player2 = input("Enter your name (Player 2): ")
    pp1 = 0
    pp2 = 0
    turn = 0
    willing = True

    while willing:
        if turn % 2 == 0:
            print(player1, "Your turn")
            current_player = player1
        else:
            print(player2, "Your turn")
            current_player = player2

        picked_movie = random.choice(movies)
        qn = create_question(picked_movie)
        print(qn)
        modified_qn = qn
        not_said = True

        while not_said:
            letter = input("Enter your letter: ").lower()

            if is_present(letter, picked_movie):
                modified_qn = unlock(modified_qn, picked_movie, letter)
                print(modified_qn)
                d = input("Press 1 to guess the movie or 2 to guess another letter: ")
                if d == '1':
                    ans = input("Your answer: ").lower()
                    if ans == picked_movie.lower():
                        if turn % 2 == 0:
                            pp1 += 1
                            print("Correct!")
                            print(player1, "Your score:", pp1)
                        else:
                            pp2 += 1
                            print("Correct!")
                            print(player2, "Your score:", pp2)
                        not_said = False
                    else:
                        print("Wrong answer, try again.")
            else:
                print(letter, "not found")

            c = input("Press 1 to continue or 0 to quit: ")
            if c == '0':
                print(player1, "Your score: ", pp1)
                print(player2, "Your score: ", pp2)
                print("Thanks for playing")
                print("Have a nice day")
                willing = False
                break

        turn += 1

play()
