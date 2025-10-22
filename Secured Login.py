import random
def inn():
    for i in range(0,4):
        if i == 3:
            print('\n')
            print('Sorry you have reached the limit and you have invalid name')
            return False
            break
        print('\n')
        A = input('Enter your name: ')
        if A == 'Parithi':
            return True
            break
        else:
            print('Unauthorized Username ^_^')
            continue
class login:
    def __init__(self):
        self.novar_lst = []
        self.symbols_lst = []
        self.char_lst = []
    def random_symbols(self):
        random_symbols2 = ['!','@','#','$','%','&','?']
        for i in range(0,2):
            random_symbol1 = random.randint(0,7)
            self.symbols_lst.append(random_symbols2[random_symbol1])
    def execute2(self):
        try:
            self.random_symbols()
            return True
        except:
            return False
    def random_numbers(self):
        for i in range(0,8):
            novalues = random.randint(0,9)
            self.novar_lst.append(novalues)
    def execute1(self):
        try:
            self.random_numbers()
            return True
        except:
            return False
    def random_characters(self):
        random_charvar = 'abcdefghijklmnopqrstuvwxyz'
        for j in range(0,8):
            random_charlst = []
            random_charvar1 = random.randint(0,25)
            char_var = random_charvar[random_charvar1]
            char_var1 = char_var.swapcase()
            random_charlst.append(char_var)
            random_charlst.append(char_var1)
            self.char_lst.append(random_charlst)
    def execute(self):
        try:
            self.random_characters()
            return True
        except:
            return False
#--------------------------------------------------------------------------------------------------------------------
class making:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
    def made(self):
        output = []
        def symbols():
            f = random.randint(0,10)
            if f%2 == 0:
                w = random.randint(0,1)
                q = self.z[w]
                output.insert(8,q)
            else:
                w = random.randint(0,1)
                q = self.z[w]
                output.insert(7,q)
        def num():
            for i in range(0,5):
                w = random.randint(0,7)
                q = self.x[w]
                output.append(str(q))
        def character1():
            char = []
            for i in range(0,5):
                w = random.randint(0,7)
                q = self.y[w]
                char.append(q)
            return char
        def character2(char):
            P = random.randint(0,10)
            if P%2 == 0:
                i = 1
                while i<=10:
                    x = random.randint(0,4)
                    y = random.randint(0,1)
                    z = char[x]
                    q = z[y]
                    output.insert(i,q)
                    i+=2
            else:
                i = 0
                while i<=10:
                    x = random.randint(0,4)
                    y = random.randint(0,1)
                    z = char[x]
                    q = z[y]
                    output.insert(i,q)
                    i+=2
        num()
        H = character1()
        character2(H)
        symbols()
        return output
#--------------------------------------------------------------------------------------------------------------------
def details1():
    print('it will give some details about this......')
    print('\n')
    print('''
>> novalue variable gives random values for each iteration and appends in the list called "self.novar_lst"
   and the values that are appended are:
>> Here, random_charlst is a list
>> random_charvar consists of all alphabets within a single string 
>> random_charvar1 is a variable which produces a random number from 0 to 25
>> char_var stores an single element that gets from the random_charvar with the index produced by random_charvar1
>> char_var1 will the swap all the cases
>> The char_var and char_var1 are appended as a list in the random_charlst, this process is repeated
    for iteration and all the stuffs are stored as nested lists.
>> the main list that stores all the values in nested lists are:
>> random_symbols are the list of 5 symbols: ['!','@','#','$','%','&','?']
>> random_symbols1 are the variable which produces random values for the index
>> and the values are appended in the list called self.symbols_lst:

>>>>there is a error which is because of complexity and that happend because
    every random process are kept in the same function and
   it is correct by alloting a seperate functions to all the random processes.
  
>>>>the length of something is equal to the n-1 of the index

"in the membership operator(dot operator) the white space can also be used to pass through the condition" ''')

            
#--------------------------------------------------------------------------------------------------------------------
final = login()    
B = inn()
if B == True:
    a = final.execute()
    b = final.execute1()
    c = final.execute2()
    if a == True and b == True and c == True:
        print('All set!!!      everything was done!!!')
    else:
        print('Something was gone wrong, Please try again!!!')
        print('\n')
        Fu = input('type any key to get details: ')
        print('--------------------------------------')
        print('checking every actions...........')
        a = final.execute()
        if a == True:
            print('\n')
            print('characters ^_^')
        else:
            print('mistake, retry')
        b = final.execute1()
        if b == True:
            print('numbers ^_^')
        else:
            print('Mistake, retry')
        c = final.execute2()
        if c == True:
            print('symbols ^_^')
        else:
            print('Mistakes, retry')
print('\n')
E = input('Press any key to continue: ')
if a == True and b == True and c == True:
    Numbers = final.novar_lst
    Characters = final.char_lst
    Symbols = final.symbols_lst
    make = making(Numbers,Characters,Symbols)
    P = make.made()

fuc = 'abcdefghijklmnopqrstuvwxyz'
fuc1 = random.randint(0,25)
fuc2 = fuc[fuc1]
for i in range(0,len(P)):
    fuc3 = P[i]
    fuc2+=fuc3
print(fuc2)

Password = input("Enter the password: ")
if Password == fuc2:
    print('You are authorized to go inside...')
else:
    print('You are not authorized...')

details = input()
if details in 'Give me some details or Details':
    #details1()
    print('The details are commented...')



    
