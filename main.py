from stats import count_words, count_characters, sort_characters
import sys


def get_book_text(file_path):
    with open(file_path) as f:
        file_content = f.read()
    return file_content


def loop_sorted_list(sorted_list):
    strings_list = []
    for dictionary in sorted_list:
        character_info = f"{dictionary["char"]}: {dictionary["num"]}"
        strings_list.append(character_info)

    return "\n".join(strings_list)


def print_report(path, word_count, character_info):
    print(f"""
============ BOOKBOT ============
Analyzing book found at {path}...
----------- Word Count ----------
Found {word_count} total words
--------- Character Count -------
{character_info}
============= END ===============""")





def main():
    if len(sys.argv) == 2:
        path_book = sys.argv[1]
        content_book = get_book_text(path_book)
        all_words = count_words(content_book)
        all_characters = count_characters(content_book)
        sorted_list_characters = sort_characters(all_characters)

        print_report(path_book, all_words, loop_sorted_list(sorted_list_characters))
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
  


main()
    




