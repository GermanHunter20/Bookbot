import sys
from stats import get_word_count, get_chars_set, chars_dict_to_sorted_list

def get_book_text(path):
    with open(path) as f:
        return f.read()

def print_report(book_path, word_count, list):
    print(
        "============ BOOKBOT ============\n"
        f"Analyzing book found at {book_path}\n"
        "----------- Word Count -----------\n"
        f"Found {word_count} total words\n"
        "--------- Character Count ---------"
    )
    for char in list:
        key, value = char
        if key.isalpha():
            print(f"{key}: {value}")
        else:
            pass
    print("============= END =============")




def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
    text = get_book_text(book_path)
    word_count = get_word_count(text)
    dict = get_chars_set(text)
    list = chars_dict_to_sorted_list(dict)
    print_report(book_path, word_count, list)

main()
