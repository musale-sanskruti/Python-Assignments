def Chk_vowel_consonant(Alphabet):

    Alphabet = Alphabet.lower()

    if(Alphabet >= 'a' and Alphabet <= 'z'):

        if(Alphabet == 'a' or Alphabet == 'e' or Alphabet == 'i' or Alphabet == 'o' or Alphabet == 'u'):
            return "Vowel"
        
        else:
            return "Consonant"

    else:
        return "Invalid Input, Enter an Alphabet."

def main():
    ch = input("Enter a Character : ")

    if(len(ch) == 1):
        Ans = Chk_vowel_consonant(ch)

        print(Ans)

    else:
        print("Enter only one Character.")

if __name__ == "__main__":
    main()