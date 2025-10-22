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
            print("lib.gen.rus.ec")
            return True
            break
        else:
            print('Unauthorized Username ^_^')
            continue

class generator:
    def __init__(self):
        self.output = []
        self.outputt = ''

    def random_symbols(self):
        a = ['!','@','#','$','%','&','?']
        for i in range(2):
            j = random.randint(2,10)
            b = random.randint(0,7)
            try:
                self.output.insert(j,a[b])
            except:
                i = 5
                self.output.insert(i,a[b])
                i+=3
        
    def random_numbers(self):
        d = random.randint(0,10)
        if d%2 == 0:
            i = 0
            while i<=10:
                c = random.randint(0,9)
                self.output.insert(i,str(c))
                i+=2
        else:
            i = 1
            while i<=11:
                c = random.randint(0,9)
                self.output.insert(i,str(c))
                i+=2

    def random_characters(self):
        e = 'abcdefghijklmnopqrstuvwxyz'
        for i in range(11):
            h = random.randint(0,10)
            f = random.randint(0,25)
            if h%2 == 0:                
                self.output.append(e[f])
            else:
                self.output.append(e[f].swapcase())

    def variable(self):
        j = 'abcdefghijklmnopqrstuvwxyz'
        k = random.randint(0,25)
        l = random.randint(1,10)
        if l%2 == 0:
            self.outputt = j[k]
        else:
            self.outputt = j[k].swapcase()
        return self.outputt
            
    def execution(self):
        self.random_characters()  
        self.random_numbers()

    def execution_1(self):
        self.random_symbols()
        return self.output
        
    
#---------------------------------------------------------------------------------------------------------------------

print('-----------------------------PASSWORD GENERATOR---------------------------------')
inn()
final = generator()
final.execution()
a = input('type get to get a random password: ')
P = final.execution_1()
outputt = final.variable()
for i in P:
    outputt+=i
print('\n')
print(outputt)
print(len(outputt),'characters are there in the password')


    
    


