def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()

def count_words(text):
    word_count = text.split()
    return len(word_count)

def count_char(text):
    text_lower = text.lower()
    char_dict = {}
    for char in text_lower:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def sort_on(items):
    return items["num"]

def sort_char_dict(text):
    char_dict = count_char(text)
    sorted_list = []
    for i in char_dict:
        if i.isalpha():
            sorted_list.append({"char": i, "num": char_dict[i]})
    sorted_list.sort(reverse = True, key = sort_on)
    return sorted_list