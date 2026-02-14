#Cleaning Text Steps
# 1. Create a text file and take text from it 
# 2. Convert the letter into lowercase ( "Apple" is not equal to "apple")
# 3. Remove punctuations like .,!? etc. (Hi! this is buildwithpython)

import string
from collections import Counter
import matplotlib.pyplot as plt 
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Read text from file
text = open("read1.txt", encoding = "utf-8").read() #read2.txt for another graph

# Convert to lowercase for consistency
lower_case = text.lower()

# str1: specifies the list of characters that need to be replaced 
# str2: specifies the list of characters with which the characters need to be replaced
# str3: specifies the list of characters that needs to be deleted
# Returns: returns the translation table which specifies the conversion that can be used 

# Remove punctuation from text
cleaned_text = lower_case.translate(str.maketrans("","",string.punctuation))

# Tokenize text into individual words
tokenized_words = word_tokenize(cleaned_text, "english")

# Remove stop words (common words like 'the', 'is', 'at' that don't carry much meaning)
final_words = []
for word in tokenized_words:
    if word not in stopwords.words("english"):
        final_words.append(word)

# NLP Emotion Algorithm
# 1. Check if the word in the final word list is also present in emotion.txt
# - open the emotion file
# - loop through each line and clear it
# - extract the word and emotion using split
# 2. If word is present -> Add the emotion to emotion_list
# 3. Finally count each emotion in the emotion list

emotion_list = []
with open("emotions.txt", "r") as file:
    for line in file:
        clear_line = line.replace("\n","").replace(",","").replace("'","").strip()
        word, emotion = clear_line.split(":")
        
        if word in final_words:
            emotion_list.append(emotion)

# Print the list of emotions found
print(emotion_list)

# Count frequency of each emotion
w = Counter(emotion_list)
print(w)

# Sentiment analysis function using VADER
def sentiment_analyse(sentiment_text):
    score = SentimentIntensityAnalyzer().polarity_scores(sentiment_text)
    neg = score["neg"]
    pos = score["pos"]

    if neg > pos:
        print("Negative Sentiment")
    elif pos > neg:
        print("Positive Sentiment")
    else:
        print("Neutral Vibe")

# Analyze overall sentiment of the text
sentiment_analyse(cleaned_text)

# Create bar chart visualization of emotion distribution
fig, ax1 = plt.subplots()
ax1.bar(w.keys(), w.values())
fig.autofmt_xdate()
plt.savefig("graph.png")
plt.show()