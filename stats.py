def get_num_words(filepath):
    with open(filepath) as f:
        file_contents = f.read()

    dict_list = {}
    for i in file_contents:
        i = i.lower()
        if i in dict_list:
            dict_list[i] += 1
        else:
            dict_list[i] = 1

    return len(file_contents.split()), dict_list

def sort_on(items):
    return items["num"]

def sort_dict (input_dict):
    output_dic = []
    for key in input_dict:
        if key.isalpha():
            inner_dict = {}
            inner_dict["char"] = key
            inner_dict["num"] = input_dict[key]
            output_dic.append(inner_dict)

    output_dic.sort(reverse=True, key=sort_on)
    return output_dic



