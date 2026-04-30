import random
import string 

st = (input("Enter the message:"))
words = st.split(" ")
coding = int(input("Enter 1 to Encode and 0 to Decode:"))
coding = True if coding ==1 else False
if coding:
    for word in words:
        if(len(word) >= 3):
            print(random.choice(string.ascii_letters) + word[1:] + word[0] + random.choice(string.ascii_letters) , end = " ")
        elif(len(word) < 3):
            print(word[1] + word[0])
        else:
            print(random.choice(string.ascii_letters) + word[1:] + word[0] + random.choice(string.ascii_letters) , end = " ")
else:  
    for word in words:
       if(len(word) >= 3):
        stripped = word[1:-1]
        print(stripped[-1] + stripped[:-1], end = " ")
       elif(len(word) < 3):
            print(stripped[1] + stripped[0], end = " " )
    
       else:
            print(word[1:-1])
        
