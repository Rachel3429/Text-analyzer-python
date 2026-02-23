# Text-analyzer-python
A Python-based text analyzer project that processes text files and generates statistical reports.
[readme.md](https://github.com/user-attachments/files/25493209/readme.md)
                                                     📄 Text Analyzer

     This project is based on a Text Analyzer built with Python. In this program, it reads the text file 
from the path specified by the user and analyzes the content and generates the reports that include
            1. Number of words
            2. Number of sentences
            3. Number of paragraphs
            4. Top 5 most common words (excluding stop words)

                                                   🛠 How It Works......

The program asks you to enter the path of a .txt file. After your input, it reads the content of that file and starts 
to analyze it. While analyzing, all words are converted to lowercase because Python is case-sensitive, so converting 
everything to lowercase ensures that words like 'The',' THE', and 'the' are treated as the same word.

This program calculates total words(split by space), sentences(split by"."), Paragraphs(split by line breaks \ n\n) in the program. 
After that it filter out common stop words(like "the", "is", "in", "on", "and", "a", "an", "of", "to", "with", "for",
"by", "it", "this", "that", "as", "at", "will", "be") and finds the top 5 most used words. The analyzer skips the first 
line of the file, assuming it's a topic or heading, not part of the main content. it counts only the main content.
If the file has only one line(just a topic), the program shows a message that there's not enough content to 
analyze. This helps to avoid misleading results when a file doesn't have real content to evaluate.

As a summary, this simple Text Analyzer helps you break down your text into meaningful insights. Skipping the topic, 
focusing on real content, and filtering out common words gives you a clear look at what matters in your 
writing. It's not just counting words — it's understanding your text, one line at a time! 💡📄
