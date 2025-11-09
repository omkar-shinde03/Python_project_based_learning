

# step  1  --  importing requirede libs

from spellchecker import SpellChecker

# step too -- creating core class for app

class spellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()
        
    
    # function for correcting the texts 
    
    def correct_text(self,text):
        words = text.split() # spliting
        
        
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f'correcting "{word}" to "{corrected_word}")')
                corrected_words.append(corrected_word)
            else:
                corrected_words.append(word)

        # returning the corrected sentence
        return ' '.join(corrected_words)
    
# app runing function 
    def run(self):
        print("\n-----------SPELL CHECKER-------------")
        
        while True:
            text = input ("Enetr the text to chek the spelling ")
            
            if text.lower() == 'exit':
                print('CLOSING THE APP.... C YAA')
                break
            corrected_text = self.correct_text(text)
            print(f'Corrected text:{corrected_text}')
            
# staderd sentax for app run or file port chek 

if __name__ == "__main__":
    spellCheckerApp().run()