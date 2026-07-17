def get_word_count(text):
    split = text.split()
    counter = 0
    for word in split:
        counter += 1
    return counter



def get_chars_set(text):
    charakters = {}
    text = text.lower()

    for chars in text:
        if chars in charakters:
            charakters[chars] += 1
        else:
            charakters[chars] = 1
    return charakters

def sort_on(charakter_tub):
    return charakter_tub[1]

def chars_dict_to_sorted_list(charakters):
    charakter_tub_list = []

    for charakter in charakters:
        count = charakters[charakter]
        charakter_tub_list.append((charakter, count))

    charakter_tub_list = sorted(charakter_tub_list, reverse=True, key=sort_on)




    
    return charakter_tub_list