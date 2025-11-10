import random
def choose():
    
    words=['rainbow','computer','science','maths','beti','veere','reverse','water','board']
    pick=random.choice(words)
    return pick

def jumble(word):
    jumbled= "".join(random.sample(word,len(word)))
    return jumbled
    
def thank(p1n,p2n,p1,p2):
        print(p1n,'Your score is:',p1)
        print(p2n,'Your score is:',p2)
        print('Thanks for playing')
        print('Have a nice day')

def play():
    p1name=input("Enter player1 name:")
    p2name=input("Enter player2 name:")
    turn =0
    pp1=0
    pp2=0
    
    while(1):
        picked_word=choose()
        qn=jumble(picked_word)
        print(qn)

        #player 1
        if turn%2==0:
            print(p1name,"Your name")
            ans=input("Whts in ur mind?")
            if ans==picked_word:
             pp1=pp1+1
            print('Your score is:',pp1)
        else:
            print("Better luck next time,I thought:",picked_word)
            
            #player 2
    else:
        print(p2name,"Your name")
        ans=input("Whts in ur mind?")
        if ans==picked_word:
            pp2=pp2+1
            print("Your score is:",pp2)
        else:
            print("Better luck next time,I thought:",picked_word)
    c=input("Press 1 to continue and 0 to quit:")
    if c=='0':
        thank(p1name,p2name,pp1,pp2)
        break
        
    turn=turn+1
play()  