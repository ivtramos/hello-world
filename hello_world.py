import random 
import time 
print ()
print ("hello, world!✨")
print ("let's see if this works lol") 
print () 

cositas = [ "✨", "🍄", "💫", "🧬", "⭐️"]
for x in range (3): 
    line= " "
    for j in range (12):
        line += random.choice(cositas) + " "
        
        print(line)
        time.sleep(0.5)
print ()
print("yippee it worked 🍄💓") 