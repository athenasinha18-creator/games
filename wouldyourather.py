import random
import time
print("=" * 44)
print("   WELCOME TO THE SLEEPOVER!")
print("   FRIENDSIES: WOULD YOU RATHER?")
print("=" * 44)
print(r"""
          /\\
         /  \\
        /____\\
        | [] |
        |____|
     Let's get the sleepover started!
""")
print("Grab a seat wherever we are and get ready for a silly challenge!\n")
for i in range(5,0,-1):
    time.sleep(1)
    print(i)

summercamp = []
summercamp.append("Would you rather give up your phone for a year or give up all desserts for a year?")
summercamp.append("Would you rather be famous for something embarrassing or completely unknown forever?")
summercamp.append("Would you rather have a duck follow you everywhere or have a tiny horse live in your room?")
summercamp.append("Would you rather sneeze glitter or hiccup like a chicken?")
summercamp.append("Would you rather speak in song lyrics or rhyme every sentence?")
summercamp.append("Would you rather have a laugh that sounds like a car alarm or a sneeze that sounds like a trumpet?")
summercamp.append("Would you rather fight one giant hamster or 100 tiny penguins?")
summercamp.append("Would you rather be able to pause time or rewind time?")
summercamp.append("Would you rather be able to read minds or see 10 minutes into the future?")
summercamp.append("Would you rather have unlimited money but no free time or unlimited free time but average money?")
summercamp.append("Would you rather forget your past or never be able to make new memories?")  
summercamp.append("Would you rather always be lucky or always make the right decisions?")
summercamp.append("Would you rather be able to visit the past or the future?")
summercamp.append("Would you rather have no Wi-Fi for a month or no music for a month?")
summercamp.append("Would you rather have to wear the same outfit every day or eat the same meal every day?")

for i in range(15):
    input(random.choice(summercamp))

print("\nYour campfire question:")
print(random.choice(summercamp))
print("\nThink of your answer and have fun!")

