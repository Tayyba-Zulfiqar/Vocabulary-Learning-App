import csv 
import json
import re


# 1.1 is to read in the words file and process it:
def load_words_from_csv(file_path):
    with open(file_path,'r') as f:
        reader = csv.reader(f)
        words =[]
        for row in reader:
            if row:
                words.append(row[0])
        return words
    
# 1.2 is to read in the definitions file and process it:
def load_definitions_from_json(file_path):
    with open(file_path,'r') as f:
        definitions = json.load(f)
    return definitions

def normalize(text):
    return re.sub(r'[^\w\s]', '', text).lower().strip()

def test_users(words,definitions):
    '''test users with definitions:'''
    top_score = 0
    encounter_words = set() #which words user have already encountered ==> set remove duplications

    for word in words:
        print(f'\nDefine: {word}')

        #if we have words that isnt defined , skip it because its an error:
        if word not in definitions:
            print('\nDefinition not found for this word. Skipping .... ')
            continue  

        definition = definitions[word] 

        #if its first encounter with word, show definition:
        if word not in encounter_words:
            print(f'\n{word} ---> {definition}')
            encounter_words.add(word)   
            continue  

        user_input = input('Answer: ').strip()

        #check if the input matches the definition:
        if normalize(user_input) != normalize(definition):
            print('\nGame Over!')
            print(f'\nTop Scores : {top_score}')
            print(f'\nYou failed on the word : {word}')
            print(f'\nCorrect Definition : {definition}')
            return 
        
        # add the word to encountered word and set score:
        encounter_words.add(word)
        top_score +=1
        print('Correct!')

    # we have learnt all words:
    print('\nCongratulations ! You have completed the game')
    print(f'Top Scores: {top_score}')


if __name__ == '__main__':
    #file paths:
    csv_file_path = 'words_history.csv'
    json_file_path= 'definitions.json'

    #load data:
    words = load_words_from_csv(csv_file_path)
    definitions = load_definitions_from_json(json_file_path)

    # start the game:
    print('Welcome to the Word Dicitonary Game <3 ')
    test_users(words,definitions)
