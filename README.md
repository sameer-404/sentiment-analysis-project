# 📊 Sentiment Analysis Project

A Python-based sentiment analysis tool that analyzes emotions in text using Natural Language Processing (NLP) and visualizes the results.

## 🎯 Project Overview

This project performs emotion detection and sentiment analysis on text data. It identifies emotional words, counts their frequency, and determines whether the overall sentiment is positive, negative, or neutral.

## ✨ Features

- **Text Preprocessing**: Converts text to lowercase, removes punctuation, and tokenizes words
- **Stop Word Removal**: Filters out common words that don't carry emotional meaning
- **Emotion Detection**: Maps words to emotions using a custom emotion lexicon
- **Sentiment Analysis**: Uses VADER (Valence Aware Dictionary and sEntiment Reasoner) to determine overall sentiment
- **Data Visualization**: Generates bar charts showing emotion distribution

## 🛠️ Technologies Used

- **Python 3.12**
- **NLTK** - Natural Language Toolkit for text processing
- **Matplotlib** - Data visualization
- **VADER** - Sentiment analysis
- **Collections.Counter** - Frequency counting

## 📁 Project Structure
```
SENTIMENT_ANALYSIS/
├── main.py              # Main analysis script
├── twitter_analysis.py  # Twitter data collection (currently non-functional)
├── emotions.txt         # Emotion lexicon mapping words to emotions
├── read1.txt           # Sample text input 1
├── read2.txt           # Sample text input 2
├── graph1.png          # Emotion visualization for text 1
├── graph2.png          # Emotion visualization for text 2
└── README.md           # Project documentation
```

## 🚀 Setup & Installation

1. **Clone the repository**
```bash
   git clone https://github.com/YOUR_USERNAME/sentiment-analysis-project.git
   cd sentiment-analysis-project
```

2. **Install required packages**
```bash
   pip3 install nltk matplotlib
```

3. **Download NLTK data**
```python
   import nltk
   nltk.download('punkt')
   nltk.download('stopwords')
   nltk.download('vader_lexicon')
```

## 💻 Usage

1. **Prepare your text data**
   - Add your text to `read.txt` (or rename `read1.txt`/`read2.txt` to `read.txt`)

2. **Run the analysis**
```bash
   python3 main.py
```

3. **View results**
   - Emotion counts will be printed to console
   - Sentiment classification (Positive/Negative/Neutral) will be displayed
   - `graph.png` will be generated with emotion distribution visualization

## 📊 Sample Results

### Analysis 1
![Emotion Distribution - Sample 1](graph1.png)

### Analysis 2
![Emotion Distribution - Sample 2](graph2.png)

**Sample Console Output:**
```
['joy', 'sadness', 'fear', 'anger', 'trust', ...]
Counter({'positive': 45, 'trust': 32, 'fear': 28, 'sadness': 15, ...})
Positive Sentiment
```

## ⚠️ Note on Twitter Integration

The `twitter_analysis.py` script was originally designed to collect tweets using GetOldTweets3 library. However, **Twitter/X has deprecated old scraping methods and now requires official API access with authentication**. 

### Current Limitations:
- Free Twitter API tier only allows recent tweets (last 7 days)
- Historical tweet collection requires paid API access
- Twitter API now requires Bearer Token authentication
- For this reason, the project currently uses static text files for analysis

### Alternative Data Sources:
- Manual text input in `read.txt`
- Pre-downloaded tweet datasets from Kaggle
- Other social media text data

## 🎓 Learning Outcomes

This project demonstrates:
- Text preprocessing techniques
- Natural Language Processing fundamentals
- Sentiment analysis implementation
- Data visualization with Python
- Working with external data sources
- Emotion detection using lexicon-based approaches

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

**Sameer Yogi**
- Project created as part of learning NLP and sentiment analysis

## 🙏 Acknowledgments

- Based on tutorial concepts from various YouTube NLP tutorials
- NLTK library for providing powerful NLP tools
- VADER sentiment analysis tool

---

**Note**: This is an educational project created for learning purposes. The emotion lexicon and analysis methods can be further refined for production use.
