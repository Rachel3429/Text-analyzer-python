print("Hi there, you entered to analyze your text!! 😊")

# Function to read the file
def read_text_file(file_name):
    try:
        with open(file_name, "r") as file:
            lines = file.readlines()  # Read all lines
        if len(lines) <= 1:
            print("❌ File only contains a topic or one line, not enough for analysis.😢")
            return None
        else:
            content = "".join(lines[1:])  # Skip the first line(topic)
            print("✅ File successfully read (excluding topic)")
            return content
    except FileNotFoundError:
        print("❌ File not found 😢")
        return None

# Stop words list
stop_words = ["the", "is", "in", "on", "and", "a", "an", "of", "to", "with", "for", "by", "it", "this", "that", "as", "at","will","be"]

def analyze_text(text):# Analyze the text
    words = text.split() #words are split by space
    sentences = text.split(".")  #sentences are split by"."
    paragraphs = text.split("\n\n") #paragraphs are split by empty lines

    word_count = len(words)
    sentence_count = len(sentences)
    paragraph_count = len(paragraphs)


    word_list = [] #lowercase the words(case sensitive)
    for word in words:
        word = word.lower()
        if word not in stop_words:
            word_list.append(word)

    word_frequence = {} # Count word frequency
    for word in word_list:
        if word in word_frequence:
            word_frequence[word] += 1
        else:
            word_frequence[word] = 1

    # Get top 5 common words
    top_words = sorted(word_frequence.items(), key=lambda x: x[1], reverse=True)[:5]

    return word_count, sentence_count, paragraph_count, top_words

# Function to write the report to a file
def write_report(word_count, sentence_count, paragraph_count,top_words):
    with open("report.txt", "w") as file:
        file.write(f"""---------------------Text Analysis Report---------------------
Words: {word_count}
Sentences: {sentence_count}
Paragraphs: {paragraph_count}

Top 5 Common Words:\n""")
        for word, frequency in top_words:
            file.write(f"{word} - {frequency}\n")

# Run the program
file_path = input("Please enter the path of the text file to analyze: ")
text = read_text_file(file_path)

if text is not None: #if text is not empty then run
    word_count, sentence_count, paragraph_count, top_words = analyze_text(text)
    write_report(word_count, sentence_count, paragraph_count, top_words)
    print("✅ Report saved to 'report.txt'")






