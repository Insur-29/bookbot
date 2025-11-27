import sys
from pprint import pprint
from stats import count_words
from stats import count_chars
from stats import sort_char_counts


if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def main():
    path = sys.argv[1]
    text = get_book_text(path)

    num_words = count_words(text)
    char_freq_count = count_chars(text)
    sorted = sort_char_counts(char_freq_count)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")

    for item in sorted:
        print(f"{item['char']}: {item['num']}")
    
    print("============= END ===============")

if __name__ == "__main__":
    main()