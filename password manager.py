def login():
    wrong = []
    for i in range(1,4):
        if i == 3:
            wrong.append(i)
        print('\n')
        username = input('Username: ')
        passwor = input('Password: ')
        if passwor == 'Hello;' and username == 'Parithi':
            print('The password and username is correct--')
            return True
        elif passwor == ' ':
            return 'space'
        elif passwor == 'info':
            print('> the current password is "Hello;"')
            print('> type "fuck;;;" to get the special access for the passwords saved ^_^ ')
            print('> The index of the title is equal to the index of the password ^_^ ')
        else:
            print('Wrong Username or password  ^_^')
            continue
    if sum(wrong) == 3:
        print('''Your are not authorized to access the content
             because you have entered the password wrong for more than the limit ^_^ ''')
        return False
def special():
    o = len(p)
    try:
        print('special access unlocked')
        print('There are',o,'items saved before')
        for i in range(0,o):
            print(p[i],'=',t[i])
    except:
        print('Sorry, no passwords saved yet!')
    return None    
print('-----------------------------PASSWORD MANAGER-----------------------------------')
p = []
t = []
timeup = []
log = login()
for i in range(0,100):
    if log == True:
        print('\n')
        print('add or view or quit')
        user = input('Enter what to do >> ')
        if user == 'add':
            print('\n')
            n = input('Type in the title >> ')
            p.append(n)
            a = input('Type in the password >> ')
            t.append(a)
            print('The info has been saved successfully----')
        elif user == 'view':
            print('\n')
            print('Type in the title >> ')
            a = input()
            if a in p:
                d = p.index(a)
                print('The password for',p[d],'is >>>> ',t[d])
            else:
                print('There is no such thing saved before ^_^')
        elif user == 'fuck;;;':
            special = special()   
        elif user == 'quit':
            print('^__________^')
            break
        else:
            print('Please enter what to do correctly--')
    elif log == 'space':
        break
    elif log == False:
        break
    else:
        continue
    if i == 99:
        timeup.append(i)
        break
if sum(timeup) == 99:
    print('\n')
    print('restart the application')
    y = input('type "why" to know the reason:: ')
    if y == 'why':
        print('''you have used this app upto the limits and restart to continue
                 and you can only use this for hundred(100) times ^_^ ''')
print('--------------------------------------------------------------------------------')