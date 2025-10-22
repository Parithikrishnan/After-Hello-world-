#file_input = raw_input('Enter the word: ')
import random

value = random.random()    #random between 0 and 1 \eg.0.12397849218374 





print(value)
value = random.uniform(1,10)     #random betweeen certain floating point value between the given range






print(value)
value = random.randint(1,6)         #random integer values between the range
print(value)



lst = ['hello','hi','fuckyou','hmm','fuck']
value = random.choice(lst)          #picks a random value or element from the list 
print(value)


lst = ['hello','hi','fuckyou','hmm','fuck']
value = random.choices(lst, k=10)# pick up a random value or element from the list multiple times and the elements can be repeated 
print(value)# the k value is that decides how many times we want to pick the random value and the random values can be repeated



lst = ['hello','hi','fuckyou','hmm','fuck']
value = random.choice(lst,lst1 = [18,18,5], k = 10)        
print(value)  

'''the another lst in the argument is used like a propability of displaying the elements in the
list and based on the value the elements in the list are displayed that number of times'''



deck = range(1,53)
random.shuffle(deck)
print(deck)        #used to shuffle the range of number in the list


hand = random.sample(deck, k = 10) #used to get the unique numbers from the sequence i.e gives the sample of the numbers in the list 
print(hand)









              
