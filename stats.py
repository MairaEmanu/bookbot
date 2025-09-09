def count_words(content):
    words = content.split()
    count = 0

    for word in words:
        count +=1

    return count


def count_characters(content):
    content_lower_case = content.lower()
    characters = {}

    for character in content_lower_case:
        if character.isalpha():
            if character not in characters:
                characters[character] = 1
            else:
                characters[character] += 1

    return characters

def helper_function_sort(dictionary):
    return dictionary["num"]


def sort_characters(characters):
    list_characters = []
    
    for character in characters:
        list_characters.append({"char": character, "num": characters[character]})

    
    list_characters.sort(reverse=True, key=helper_function_sort)
    return list_characters
    



    
        





