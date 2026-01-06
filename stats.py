def get_book_text (filepath): 
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def word_count(text):
    words = text.split()
    return len(words)

def char_count(text):
    chars = {}
    for char in text:
        if char.lower() in chars:
            chars[char.lower()] += 1
        else:
            chars[char.lower()] = 1
    return chars

def sort_on(items):
    return items["num"]

def print_report(items):
    char_list = []
    for item in items:
        char_list.append({"char": item, "num": items[item]})

    char_list.sort(reverse=True, key=sort_on)
    for char in char_list:
        if char['char'].isalpha():
            print(f"{char['char']}: {char['num']}") 
    
