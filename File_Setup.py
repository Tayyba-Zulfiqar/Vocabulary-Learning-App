import json
import csv


# 1.1 is to read in the definitions file and process it:
def load_vocab_from_json(file_path):
    '''Load vocab from json file:'''
    with open(file_path, 'r', encoding='utf-8') as f:   # fixed utf-8 typo
        data = json.load(f)
    result = {}

    for word, definition in data.items():
        result[word] = VocabCard(word, definition)

    # looping over every word , create its object and add it to the dictionary:
    return result  # COME BACK AND FINISH THIS LATER


def write_list_to_csv(words_list, output_file):
    with open(output_file, mode="w", newline='', encoding='utf-8') as file:  # fixed utf-8 typo
        writer = csv.writer(file, quoting=csv.QUOTE_ALL)
        for word in words_list:
            writer.writerow([word])


# 1.2 class creation:
class VocabCard:
    # defines argument we expect on creating instance of class:
    def __init__(self, word, definition, repetitions=0, interval=1,
                 ease_factor=2.5, review_counter=0, is_new=True):
        self.word = word
        self.definition = definition
        self.repetitions = repetitions
        self.interval = interval
        self.ease_factor = ease_factor
        self.review_counter = review_counter
        self.is_new = is_new

    # handle encounter with word & setting when we should encounter it next time:
    def updateCard(self):   # kept your original method name
        if self.repetitions == 0:
            self.interval = 2
        elif self.repetitions == 1:
            self.interval = 4
        else:
            self.interval = round(self.interval * self.ease_factor)

        self.repetitions += 1
        self.is_new = False
        self.ease_factor = max(1.3, self.ease_factor + 0.1)  # increment ease factor slightly

        self.review_counter = self.interval  # how many other words to be test first before reaching another word 

    # tell if word is learnt completely based on max repetition parameter
    def is_learnt(self, max_repetitions=5):
        return self.repetitions >= max_repetitions


# show current status of words and return due words:
def show_words_status(vocab_cards):
    due_words = []
    for card in vocab_cards.values():
        if card.review_counter <= 0 and not card.is_new:
            due_words.append(card)
    return due_words


# review words until they all are mastered:
def review_session(vocab_cards, max_repetitions=5):
    history = []  # track order of reviewed words
    total_reviewed_words = 0

    # spaced repetition algo:
    while True:
        # reduce review counter for all words:
        for card in vocab_cards.values():
            if card.review_counter > 0:
                card.review_counter -= 1   # fixed wrong variable

        # get due words for review:
        due_words = show_words_status(vocab_cards)

        # if not review words, introduce new word:
        if not due_words:
            filler_word = None
            for card in vocab_cards.values():
                if card.is_new:
                    filler_word = card
                    break
            if filler_word:
                filler_word.is_new = False  # word is no longer new
                print(f'Introducing a new word...: {filler_word.word}')
                history.append(filler_word.word)
                total_reviewed_words += 1
                continue
            else:
                all_learnt = True
                for card in vocab_cards.values():
                    if not card.is_learnt(max_repetitions):
                        all_learnt = False
                        break
                if all_learnt:
                    print('Congrats! you have learnt all words')
                    break

        # review due words:
        for card in due_words:   # fixed iteration (over .values())
            print(f'Reviewing : {card.word}')
            history.append(card.word)
            card.updateCard()   # kept your original method name
            total_reviewed_words += 1

    # write our history to csv file:
    output_file = 'words_history.csv'
    write_list_to_csv(history, output_file)
    print(len(history))

    return due_words


# directly runs this file:
if __name__ == '__main__':
    vocab_cards = load_vocab_from_json('definitions.json')
    print('starting the learning session now.....')
    review_session(vocab_cards)
