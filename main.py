from stats import word_count, get_book_text, char_count, print_report
import sys

def main():
    print("Usage: python3 main.py <path_to_book>")
    if(sys.argv[1] == None):
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = word_count(book_text)
    

    char_counts = char_count(book_text)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    print_report(char_counts)
    print("============= END ===============")

main()