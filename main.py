from stats import get_book_text, count_words, count_char, sort_char_dict
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        num_words = count_words(get_book_text(sys.argv[1]))
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        for i in sort_char_dict(get_book_text(sys.argv[1])):
            print(f"{i["char"]}: {i["num"]}")
        print("============= END ===============")

main()