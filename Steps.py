# Instuctions:

'''
1. Take definition.json , read it in our data and use a spaced repition 
 algorithm to create a long list where each word is encountered less and
 less often. Thus increasing the spacing between encounters as we strengthen our knowledge
 of the word
 '''

# 1.1 is to read in the definitions file and process it
# 1.2 is to create a class that keeps a track of a whole lot of properties about the word or attributes
# 1.3 is to initiate this class for every word
# 1.4 create spaced repition algorithm that introduce new words and test old ones at the approprate interval 
# 1.5 save this long list of all our words to csv file , that can later be read by our game

'''
2. create a game where a user has to get through as many items in the list 
(answer them correctly) and when they ulitmately fail , then they get a high score and 
have to start again (which also forces them to continue practicing)
'''

#2.1 create file to read spaced repeated words so we can loop over and test user continously until they fail
# and give them a score. Show definition to user if its their first time encountering the word
# 2.2 define while loop that will test users on each word, and only exit if each word is master or user fail
# 2.3 print high score or start again
