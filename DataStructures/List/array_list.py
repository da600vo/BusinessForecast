def new_list():

    newlist = {
        'elements': [],
        'size': 0,
    }
    
    return newlist

def get_element(my_list, index):
    if index < 1 or index > my_list["size"]:
        return None
    return my_list["elements"][index - 1]

def is_present(my_list, element, cmp_function):
    size = my_list["size"]
    for keypos in range(size):
        info = my_list["elements"][keypos]
        if cmp_function(element, info) == 0:
            return keypos + 1
    return -1
        

def add_first(my_list, element):
    my_list["elements"] = [element] + my_list["elements"]
    my_list["size"] += 1
    return my_list


def add_last(my_list,element):
    my_list["size"] +=1
    my_list["elements"].append(element)
    return my_list

def size(my_list):
    return my_list["size"]

def first_element(my_list):
    return my_list["elements"][0]


def is_empty(my_list):
    if my_list["size"] != 0:
        return False
    return True 

def last_element(my_list):
    return my_list["elements"][-1]

def delete_element(my_list, pos):
    if pos < 1 or pos > my_list["size"]:
        return my_list

    index = pos - 1
    my_list["elements"].pop(index)
    my_list["size"] -= 1
    return my_list


def remove_first(my_list):
    elemento = my_list["elements"][0]
    my_list["elements"] = my_list["elements"][1:]
    my_list["size"] -= 1
    return elemento

def remove_last(my_list):
    elemento = my_list["elements"][-1]
    my_list["elements"] = my_list["elements"][:-1]
    my_list["size"] -= 1
    return elemento

def insert_element(my_list, element, pos):
    index = pos - 1
    my_list["elements"] = (
        my_list["elements"][:index] +
        [element] +
        my_list["elements"][index:]
    )
    my_list["size"] += 1
    return my_list

def change_info(my_list, pos, new_info):
    if pos < 1 or pos > my_list["size"]:
        return my_list
    my_list["elements"][pos - 1] = new_info
    return my_list

def exchange(my_list, pos_1, pos_2):
    i = pos_1 - 1
    j = pos_2 - 1
    my_list["elements"][i], my_list["elements"][j] = \
        my_list["elements"][j], my_list["elements"][i]
    return my_list

def sub_list(my_list, pos_i, num_elements):

    index = pos_i - 1
    sub_elements = my_list["elements"][index:index + num_elements]

    lista_nueva = {
        "elements": sub_elements,
        "size": len(sub_elements)
    }

    return lista_nueva