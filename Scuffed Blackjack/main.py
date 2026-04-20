import random



#Globals
cards = ['1','2','3','4','5','6','7','8','9','10','J','Q','K','A']


def startBJ():
    startBind = int(input('How much do you want to put in? '))

    
def dealCards():
    randomCardone = random.choice(cards)
    randomCardtwo = random.choice(cards)

    print('Your cards are ' + randomCardone + ' and ' + randomCardtwo )

    ######################### 
    ghostValue1 = 0
    ghostValue2 = 0
    initialT = 0
    newT = 0
    firstCard = 0
    secondCard = 0  
    drawn = 0 
    drawnValue = 0
    drawnCard = 0
    cont1 = str()
    
    #######################

    if randomCardone == 'J':
        ghostValue1 = 11
    if randomCardone == 'Q':
        ghostValue1 = 12
    if randomCardone == 'K':
        ghostValue1 = 13
    if randomCardone == 'A':
        ghostValue1 = 14
    if  randomCardtwo == 'J':
        ghostValue2 = 11
    if  randomCardtwo == 'Q':
        ghostValue2 = 12
    if randomCardtwo == 'K':
        ghostValue2 = 13
    if randomCardtwo == 'A':
        ghostValue2 = 14

    if randomCardone.isdigit():
       firstCard = int(randomCardone)
    else:
        pass

    if randomCardtwo.isdigit():
        secondCard = int(randomCardtwo)
    else:
        pass
    
     
    if  randomCardone == 'J' or randomCardtwo == 'J' or randomCardone == 'Q' or randomCardtwo == 'Q' or randomCardone == 'K' or randomCardtwo == 'K' or randomCardone == 'A' or randomCardtwo == 'A':
        
        initialT = firstCard + secondCard + ghostValue1 + ghostValue2
    else:
        initialT = firstCard + secondCard
    newT = initialT

    ###
    #print(ghostValue1, ghostValue2)
    #print(firstCard, secondCard)
    #print(initialT)
    ###

    if initialT > 21:
        print('You Lose!')
    elif initialT == 21:
        print('You Win!')

    while initialT < 21:
        cont1 = input('Do you want to draw again? y/n ')

        if cont1 == 'y':
            drawn = random.choice(cards)
            print ('Your drawn card is ' + drawn)
            ######

            if drawn == 'J':
                drawnValue = 11
            if drawn == 'Q':
                drawnValue = 12
            if drawn == 'K':
                drawnValue = 13
            if drawn == 'A':
                drawnValue = 14

            if drawn.isdigit():
               drawnCard = int(drawn)
            else:
                pass          
            
            if  drawn == 'J'   or drawn == 'Q'  or drawn == 'K' or drawn == 'A':

                newT = initialT+ drawnValue 
            else:
                newT = initialT + drawnCard

            ######

            #print(newT)

        elif cont1 != 'y':
            
            print('Your total is ' + str(newT))
            if newT > 21:
                print('You Lose!')
            elif newT == 21:
                print('You Win!')
            else:
                pass
            break
    

def playGame():
    #startBJ()
    dealCards()
    #counter()

playAgain = str
while True:
    playGame()
    playAgain = input("Would you like to play again? y/n ")
    if playAgain == "y":
        pass
    else:
        break