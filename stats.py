def word_count(book_text):
    words = book_text.split()
    return len(words)


def char_count(book_text):
    char_dict = {}
    for char in book_text:
        lower_char = char.lower()
        if lower_char in char_dict:
            char_dict[lower_char] += 1
        else:
            char_dict[lower_char] = 1
    return char_dict


def sort_on(ex):
    return ex["num"]


def list_of_dicts(num_char_dict):
    sorted_list = []
    for ch in num_char_dict:
        sorted_list.append({"char": ch, "num": num_char_dict[ch]})
    sorted_list.sort(key=sort_on, reverse=True)
    return sorted_list
