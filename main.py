import sys
from stats import get_num_words, get_char_count, text_char_report

def main():
    sys_len = len(sys.argv)
    if sys_len < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    elif sys_len == 2:
        book_text = sys.argv[1]
        count_dict = {}
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_text}")
        print("----------- Word Count ----------")
        get_num_words(book_text)
        print("--------- Character Count -------")
        text_char_report(book_text)
        print("============= END ===============")

main()
