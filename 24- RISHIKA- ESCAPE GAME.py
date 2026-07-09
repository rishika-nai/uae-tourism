## ------------ FUNCTIONS --------- ##
def blu_box():
    attempt=0
    while attempt<2:
        abb=input('Enter your answer: ')
        
        if abb.lower()=='sponge':
            riddle()
            break
        else:
            print('Wrong answer, one more try')
            attempt= attempt + 1
            
    if attempt ==2:
        restart()
        
#-------------------------------------------------------#
def alpha_val():
    num_cols = 5
    letters_per_col = (len(alpha_dict) + num_cols - 1) // num_cols  

    print("+--------+--------+--------+--------+--------+")

    for row in range(letters_per_col):
        row_items = []
        for col in range(num_cols):
            index = row + col * letters_per_col + 1
            if index <= 26:
                row_items.append("{0}:{1}".format(index, alpha_dict[index]))
            else:
                row_items.append("        ")  
        print("| " + " | ".join("{:<6}".format(item) for item in row_items) + "|")

        print("+--------+--------+--------+--------+--------+")
        
#-------------------------------------------------------#
def red_box():
    attempt=0
    while attempt<2:
        arb=input('Enter your answer: ')
        
        if arb.lower()=='age':
            riddle()
            break
        else:
            print('Wrong answer, one more try')
            attempt= attempt + 1
            
    if attempt ==2:
        restart()
    
#-------------------------------------------------------#
    
def riddle():
    print('Yay!, Correct answer and you can move ahead')
  
#-------------------------------------------------------#
        
def restart():
    print('Better luck next time!')
    exit()

#-------------------------------------------------------#
import time
import sys

def celebrate():
    print("\n\033[1;36m🎉🎉 CONGRATULATIONS! YOU ARE FREE FROM THE GENIE! 🎉🎉\033[0m\n")
    print("""\033[1;33m
          \o/
           |
          / \\    \033[36m\n""")
    spinner = ['✨   ', ' ✨  ', '  ✨ ', '   ✨', '  ✨ ', ' ✨  ']
    
    for _ in range(4):
        for frame in spinner:
            sys.stdout.write("\r" + "\033[1;31m" + frame + "YOU ESCAPED! " + frame + "\033[0m")
            sys.stdout.flush()
            time.sleep(0.2)  # adjust speed here



##-------------------- START --------------------##

print('***'*20)
print("\t WELCOME TO THE 'ESCAPE THE GENIE' GAME ")
print('***'*20)
print("\nYou accidentally entered the genie's magical palace and disturbed the ancient treasure he was guarding. \nThe Genie believes you are trying to steal his power, so he traps you inside the palace.\nTo escape, you must outsmart him by finding the hidden key, avoiding his traps, and navigating through the mysterious rooms before he catches you.\n")
print('____'*20)


start=int(input('Enter 1 to start the game:'))
print('____'*20)


if start!=1:
    print("Seems like you want to stay trapped in here. It's recommended you play the game")
    exit()
else:
    print("\nAmazing! You're brave and you're ready to play this game. Follow the instruction.")
    
    name= input('\n----> Enter name, brave adventurer: ')
    print('\nGood luck',name,'!')
    print('____'*20)
    print('')


## ---------------- Room1 --------------- ##
print('\t\t','\033[1;37m---\033[0m'*3)
print('\t\t\033[1;37m |ROOM 1 |\033[0m')
print('\t\t','\033[1;37m---\033[0m'*3)

print('\nYou are presented with 2 vintage boxes infront of you, both have a riddle, chose your box\n[HINT:1 word answer]')
print("\033[1;34m--->Blue\033[0m")   
print("\033[1;31m--->Red\033[0m")    


vbox=input('Enter box of choice: ')

if vbox.lower()=='blue':
    print('____'*20)
    print("\n\033[1;34mYour riddle is as follows---> What is full of holes but still holds water?\033[0m")
    blu_box()
        
        
elif vbox.lower()=='red':
    print("\n\033[1;31mYour riddle is as follows---> What goes up but never comes down?\033[0m")
    red_box()

else:
    restart()
    
## ---------------- Room2 --------------- ##
print('____'*20)
print('')
print('\t\t','\033[1;37m---\033[0m'*3)
print('\t\t\033[1;37m |ROOM 2| \033[0m')
print('\t\t','\033[1;37m---\033[0m'*3)

print('\nCongrats!, You have entered Room 2!')
print('You see a magical key on the table and pick it up\n')

treasure_boxes= {'gold': [1, 2, 1, 6, 7, 4, 5, 3, 9, 5, 4, 9],
                 'silver': ['Brush', 'Pen', 'Letter', 'Feather', 'Makeup']}

print('\nSuddenly, 2 shiny treasure boxes appear!')
print('1.', "\033[1;33mGold\033[0m")    
print('2.', "\033[1;37mSilver\033[0m")  


tch=input('Enter your box choice (Gold/Silver): \n').lower()

if tch in treasure_boxes:
    items= treasure_boxes[tch]
    print(items)
else:
    restart()
    
count= int(input('Enter number of items in the box: '))

if count== len(items):
    print('Excellent!, You can now move to the next room!')
else:
    print("Don't be clumsy, enter the correct input!")
    
## ---------------- Room3 --------------- ##

print('____'*20)
print('')
print('\t\t','\033[1;37m---\033[0m'*3)
print('\t\t\033[1;37m| ROOM 3 \033[0m|')
print('\t\t','\033[1;37m---\033[0m'*3)

print('\nCongrats! This is the last room.')
print('You have to solve an encrypted message')
print("\033[4mRules for this round simple:\033[0m From the number code given below, figure out the word and if correct, you shall escape!\n")
print('Only 1 Chance, be careful!')
print('____'*20)


alpha_dict = {1:'A',  2:'B',  3:'C',  4:'D',  5:'E', 6:'F',  7:'G',  8:'H',  9:'I', 10:'J',
                 11:'K', 12:'L', 13:'M', 14:'N', 15:'O', 16:'P', 17:'Q', 18:'R', 19:'S', 20:'T',
                 21:'U', 22:'V', 23:'W', 24:'X', 25:'Y', 26:'Z'}


num_code=(6, 18, 5, 5, 4, 15, 13)

print('\nNumber code:')
print(num_code)
print('\nNumber to letter mapping:')
alpha_val()

attempt = 0
while attempt<2:
    user_word = input("\nEnter the word formed by the numbers: ").upper()

    formed_word = ''
    for num in num_code:
        formed_word = formed_word + alpha_dict.get(num)
        
    if user_word == formed_word:
        import time
        import sys
        celebrate()
        break
    
    else:
        print('\nOH NO! WRONG WORD. ONE MORE TRY\n')
        attempt= attempt+1
if attempt ==2:
    restart()


##---------------- GAME OVER ------------##