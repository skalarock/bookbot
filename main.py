import sys
from stats import (
    word_count, char_count, list_of_dicts
)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    number_of_words = word_count(book_text)
    character_counts = char_count(book_text)
    sorted_char_list = list_of_dicts(character_counts)
    print_report(sys.argv[1], number_of_words, sorted_char_list)


def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()


def print_report(book_path, num_words, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


main()
