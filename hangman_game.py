#HANGMAN GAME
import random
import time
import sys

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[36m"
RESET = "\033[0m"

def search():
   for i in range(3):
      sys.stdout.write("\r" + RED + "Searching...       " )
      sys.stdout.flush()
      time.sleep(0.1)

      sys.stdout.write("\r" + GREEN + "Searching........  " + RESET)
      sys.stdout.flush()
      time.sleep(0.1)
user_list = []
words = ["aeroplane", "frog", "abruptly", "absurd", "abyss", "affix", "askew", "avenue", "awkward", "axiom",
          "azure", "bagpipes", "bandwagon", "banjo", "bayou", "beekeeper", "bikini", "blitz", "blizzard", "boggle",
            "bookworm", "boxcar", "boxful", "buckaroo", "buffalo", "buffoon", "buxom", "buzzard", "buzzing",
              "buzzwords", "caliph", "cobweb", "cockiness", "croquet", "crypt", "curacao", "cycle", "daiquiri",
                "dirndl", "disavow", "dizzying", "duplex", "stronghold", "stymied", "subway", "swivel", "syndrome",
                  "thriftless", "thumbscrew", "topaz", "transcript", "transgress", "transplant", "triphthong",
                    "twelfth", "twelfths", "unknown", "unworthy", "unzip", "uptown", "vaporize", "vixen",
                      "vodka", "voodoo", "vortex", "voyeurism", "walkway", "waltz", "wave", "wavy", "waxy",
                        "wellspring", "wheezy", "whiskey", "whizzing", "whomever", "wimpy", "witchcraft", 
                        "wizard", "woozy", "wristwatch", "wyvern", "xylophone", "yachtsman", "yippee", "yoked",
                          "youthful", "yummy", "zephyr", "zigzag", "zigzagging", "zilch", "zipper", "zodiac",
                            "zombie"]
word = random.choice(words).lower()
hangman = {0: ("    \n "
               "      \n"
               "     "),

            1: ("   o   \n "
               "          \n"
               "         "),

            2: ("     o \n "
               "    |  \n"
               "      "),

            3: ("     o  \n"
               "    /|  \n"
               "         "),

            4: ("       o    \n "
               "     /|\\    \n"
               "         "),

            5 : ("      o    \n"
                 "     /|\\   \n"
                 "     /|"),
            
            6: ("        o    \n"
                "       /|\\  \n"
                "       /|\\")}
def main():
   running = True
   while running:
      wrong_guess = 0
      is_running = True
      
      display = ["_"] * len(word)
      print(CYAN +'Original Word : '," ".join(display)+RESET)
      print()
      time.sleep(0.1)
      while is_running:
         user_input = input( "Please Enter a letter : " + RESET).lower()
         user_list.append(user_input)
         total = user_list.count(user_input)
         if total > 1 :
            print()
            time.sleep(0.2)
            print("------------")
            print(RED+"You have already entered this character."+RESET)
            print("------------")
            print()
            continue
         

         if len(user_input) != 1:
            print()
            print("*****************")
            print (RED+"The length of character must be equal to 1."+RESET)
            print ("****************")
            print()
            continue
         if user_input in word:
            for i in range(len(word)):
               if word[i] == user_input:
                  display[i] = user_input + " "
            print()
            search()
            print()
            print()
            print (YELLOW + "******HINT*******" + RESET)
            print (" ".join(display))
            print()
            print (YELLOW + "******HINT*******"+ RESET)
            print()
            print(GREEN + f"'{user_input}' was in the word." + RESET)
            print()
            print(CYAN + 'Original Word : ', " ".join(display)+ RESET)
            print()  
         else:
            wrong_guess += 1
            hanging = hangman.get(wrong_guess)
            search()
            print()
            print("------------ ")
            print(RED + f"This is your mistake number {wrong_guess}."+ RESET)
            print(hanging)
            print("-------------")
            print (RED +"Letter Not Found." + RESET)
            print()

         if not user_input in word:  
            if 0 < wrong_guess < 6:
                  print(f"You have now {6-wrong_guess} chances remaining.")
                  print()
                  print(CYAN + 'Original Word : ', " ".join(display)+ RESET)
                  print()

         if wrong_guess == 6:
            print()
            print (RED+ "GAME OVER" + RESET)
            print()
            print (YELLOW+f"The original word was : {word}"+RESET)
            is_running = False

            run_yesno = True
            while run_yesno:

               print("**************")
               print()
               yes_no = input("Do you want to play the game again? (y/n) : ").lower()
               print()
               print("**************")

            
               if yes_no not in ["y", "n"]:
                     print()
                     print(RED +"Please enter y or n only." + RESET)
                     print()
                     continue
               else:
                     run_yesno = False

            if yes_no == "y":
               continue
            if yes_no == "n":
               print()
               print(GREEN + "THANK YOU FOR PLAYING." + RESET)
               print()
               running = False

if __name__ == "__main__":
   main()




            
            
         
                        
                        
            
            

