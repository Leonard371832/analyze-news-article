
import re 
from collections import Counter

def count_specific_word(text, word):
    

    if not text or not word: 
        return 0

    return text.lower().count(word.lower())


def identify_most_common_word(text):
    
    if not text.strip():

        return None
    words = re.findall(r'[a-zA-Z]+', text.lower())

    if not words: 
        return None

    word_counts = Counter(words)

    most_common_word = word_counts.most_common(1)[0][0]

    return most_common_word


def calculate_average_word_length(text):
    
    words = text.split()
    
    total_length = 0
    word_count = 0

    
    for word in words: 
        clean_word = ''.join(
            character for character in word
            if character.isalnum()
        )

        if clean_word: 
            total_length += len(clean_word)
            word_count += 1

    if word_count == 0:
        return 0.0

    return float(total_length / word_count)



def count_paragraphs(text):
    """
    Count paragraphs separated by empty lines.

    Parameters:
        text (str): The article text.

    """

    if not text.strip():
        return 1

    paragraph_count = 0
    inside_paragraph = False

    for line in text.splitlines():

        if line.strip(): 
            if not inside_paragraph: 
                paragraph_count += 1

            inside_paragraph = True

        else: 
            inside_paragraph = False
            
    return paragraph_count


def count_sentences(text):
    """
    Count sentences using periods, exclamation marks, and question marks.

    Parameters: 
        text (str): The article text.
        
    """

    if not text.strip(): 
        return 1

    sentence_count = (
        text.count(".")
        + text.count("!")
        + text.count("?")
    ) 

    return sentence_count

   
if __name__ == "__main__":

    # Instruction to read news article from the text file directly

    try: 

        # Read the news article 
        with open("news_article.txt", "r", encoding="utf-8") as file:
            article_text = file.read()

        print("\n==== NEWS ARTICLE ANALYSIS ====\n")

        # Storing analysis results
        results = {
            "Most common word": identify_most_common_word(article_text),
            "Average word length": calculate_average_word_length(article_text),
            "Number of paragraphs": count_paragraphs(article_text),
            "Number of sentences": count_sentences(article_text)
        }

        # For loop
        for label, result in results.items():
            print(f"{label}: {result}")

        """
        While loop 

        To allow user to search for a specific word repeatedly
        """
        while True:

            search_word = input("\nEnter a word to count (or type 'exit' to finish): ").strip() 


             # If/Else condition
            if search_word.lower() == "exit" or search_word == "":
                print("\nAnalysis completed.")
                break

            else:
                occurrences = count_specific_word(
                    article_text,
                    search_word
                ) 

                print(
                    f"The substring '{search_word}' appears "
                    f"{occurrences} time(s) in the article."
                )

    except FileNotFoundError: 
        print("Error: news_article.txt was not found.")
        print("Make sure both files are in the same folder.")





