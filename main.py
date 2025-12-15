from stats import get_num_words, sort_on, sort_dict
import sys

def main():
    if len(sys.argv)!=2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    num_words, dict_words = get_num_words(sys.argv[1])
    print(f"Found {num_words} total words")
    outputlist = sort_dict(dict_words)

    for i in outputlist:
        print(i["char"] + ":",i["num"] )

main()