import random
print("=" * 44)
print("   WELCOME TO FAMILY CHA TIME!")
print("   FRIENDSIES: WOULD YOU RATHER?")
print("=" * 44)
print(r"""
                    
                   
                  🌟
                 / \
                /    \
               / 🟡   \
              /        \
             / 🟣    🟠  \
            /            \
           / 🔴        🟢  \
          /                \
         / 🟡   🔵      🟣   \
        /____________________\
                ||||
     Let's get the family cha time started!
""")
print("Grab a seat near the christmas tree and get ready for a silly challenge!\n")
summercamp = []
summercamp.append("Would you rather give up your phone for a year or give up Christmas cookies for a year?")
summercamp.append("Would you rather be famous for accidentally ruining Christmas dinner or completely unknown at the North Pole?")
summercamp.append("Would you rather have a reindeer follow you everywhere or have a tiny elf live in your room?")
summercamp.append("Would you rather sneeze snowflakes or hiccup like a jolly elf?")
summercamp.append("Would you rather speak only in Christmas carol lyrics or rhyme every sentence like Santa?")
summercamp.append("Would you rather have a laugh that sounds like sleigh bells or a sneeze that sounds like Santa's ""ho, ho, ho""?")
summercamp.append("Would you rather race one giant reindeer or 100 tiny snowmen?")
summercamp.append("Would you rather be able to pause time on Christmas Eve or rewind time to relive Christmas morning?")
summercamp.append("Would you rather read Santa's mind or see 10 minutes into the future on Christmas Eve?")
summercamp.append("Would you rather have unlimited money for Christmas presents but no free time or unlimited free time to celebrate but only one present?")
summercamp.append("Would you rather forget every Christmas past or never make new Christmas memories?")  
summercamp.append("Would you rather always get lucky finding the best Christmas gifts or always make the right holiday decisions?")
summercamp.append("Would you rather visit Christmases of the past or see Christmas in the future?")
summercamp.append("Would you rather have no Wi-Fi for a month of Christmas or no Christmas music for a month?")
summercamp.append("Would you rather wear the same Christmas sweater every day or eat the same holiday meal every day?")

print("\nThink of your answer and have fun!")

for i in range(15):
    print()
    print(random.choice(summercamp))
    if i < 14:
        input()

