dict_report = ""

def get_num_words(book_text):
    dict_list = []
    count_dict = {}

    with open(book_text) as f:
        file_contents = f.read()
        split_string = file_contents.split()
        print(f"Found {len(split_string)} total words")
    return

def get_char_count(book_text):
    dict_list = []
    count_dict = {}

    with open(book_text) as f:
        file_contents = f.read()
        split_string = file_contents.split()

    for text in split_string:
        text_lower = text.lower()
        for t in text_lower:
            if t in count_dict:
                count_dict[t] += 1
            elif t not in count_dict:
                count_dict[t] = 1
    print(count_dict)
    return

def sort_on(dict_list):
    return dict_list["num"]

def text_char_report(book_text):
    dict_list = []
    count_dict = {}

    with open(book_text) as f:
        file_contents = f.read()
        split_string = file_contents.split()

    for text in split_string:
        text_lower = text.lower()
        for t in text_lower:
            if t in count_dict:
                count_dict[t] += 1
            elif t not in count_dict:
                count_dict[t] = 1
    for key, value in count_dict.items():
        dict_list.append({"char": key, "num": value})
    dict_list.sort(reverse=True, key=sort_on)
    for item in dict_list:
        if item["char"].isalpha() == True:
            print(f"{item["char"]}: {item["num"]}")
    return


