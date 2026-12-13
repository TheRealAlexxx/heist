import time 

def intro():
    print('''
    ██╗  ██╗███████╗██╗███████╗████████╗
    ██║  ██║██╔════╝██║██╔════╝╚══██╔══╝
    ███████║█████╗  ██║███████╗   ██║
    ██╔══██║██╔══╝  ██║╚════██║   ██║
    ██║  ██║███████╗██║███████║   ██║
    ╚═╝  ╚═╝╚══════╝╚═╝╚══════╝   ╚═╝
    ''')
    print('')
    time.sleep(2)
    print('welcome to HEIST! elon tusk has a vault under his mansion so obviously ur robbing it! your mission is to infiltrate his mansion, and steal all the money without being detected. goog luck!')
    time.sleep(3)
    print('''fist you have to choose what duisgise you are going to bring. your choices:
    1. pizza delivery man - has a poison dart hidden in the coke bottle
    2. plumber - gets a plunger (suprising
    3. fake guard - gets a keycard but they will quiz you
    ''')
    time.sleep(1)
    choose_duisgise()

def choose_duisgise():
    print('')
    duisgise=input('so, 1 (pizza delivery guy), 2 (plumber) or 3 (fake guard)? >>>')
    if duisgise == '1':
        pizza_guy()
    elif duisgise == '2':
        plumber()
    elif duisgise == '3':
        fake_guard()
    else:
        print('please choose 1, 2 or 3!')
        choose_duisgise()

def pizza_guy():
    print('hmmm... pizza...')
    time.sleep(1)
    print('''you knock on the door... the butler (do those still exist???) answers. 'hello. is mr tusk here?' you say. the butler replies 'why...?' you stutter... 'ermmm...' FINALLY you remember... 'OH yeah. i have a pizza delivery for him!' 'okay, ill take that to him right now' ''')
    time.sleep(5)
    door=input('''what do you do?
    1. shoot him with the dart (or do you want to save it for elon?)
    2. punch him and run into the mansion
    3. try to convince him to let you enter
    ''')
    if door == '1':
        print('you grab the bottle and try unscrew the blowpipe for the dart. but... it wasnt designed to be used this close... before you can even put the tube to your mouth, the butler grabs it off you and shoots you with it.')
        time.sleep(3)
        game_over()

    elif door == '2':
        print('you smash your arm into his head, and he drops to the floor, out cold (nice punch!!)')
        guard_room()

    elif door == '3':
        print('you try to convince him to let you in, but hes not taking the bait... then, you get an idea: why dont you try barter? you do exactly that: half the pizza to let you through. and suprisingly... he says yes???? what kind of butler ARE you??')
        guard_room()

    else:
        print('please enter 1, 2 or 3')
        pizza_guy()

def plumber():
    print('')

def fake_guard():
    print('')


def guard_room()
    print('you walk through the house for around 10 minutes, trying to find the safe. then, realising that you were in the wrong building (rookie mistake), finally find the room... and what you see is shocking...')


def game_over():
    print('''
    
 ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗
██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗
██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝
██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
 ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
 
 ''')
    play_again=input('would you like to play again? (y/n) >>>')
    if play_again == 'y' or play_again == 'yes':
        intro()
    else:
        print('okay! thanks for playing!')


intro()
