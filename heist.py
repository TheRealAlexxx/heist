import time 

def intro():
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
    print('')

def plumber():
    print('')

def fake_guard():
    print('')

intro()
