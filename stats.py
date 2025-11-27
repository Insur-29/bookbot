def count_words(text):
    return len(text.split())


def count_chars(string):
    char_frequency = {}
    for char in string.lower():
        
        char_frequency[char] = char_frequency.get(char, 0) + 1
    return char_frequency

    
def sort_on(item):
    return item["num"]


def sort_char_counts(char_dict):
    list_of_chars = []
    for key, value in char_dict.items():
        if key.isalpha():
            list_of_chars.append({"char":key, "num":value})
    list_of_chars.sort(reverse=True, key=sort_on)
    return list_of_chars
