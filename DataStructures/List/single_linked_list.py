from DataStructures.List import array_list as al

def new_list():
    newlist= {
        "first": None,
        "last": None,
        "size": 0,
    }
    
    return newlist

def get_element(my_list, pos):

    if pos < 1 or pos > my_list["size"]:
        return None

    current = my_list["first"]

    for i in range(1, pos):
        current = current["next"]

    return current["info"]

def is_present(my_list, element, cmp_function):
    is_in_array = False
    temp = my_list["first"]
    count = 0
    while not is_in_array and temp is not None:
        if cmp_function(element, temp["info"]) == 0:
            is_in_array = True
        else:
            temp = temp["next"]
            count += 1
    
    if not is_in_array:
        count -= 1
    return count

def add_first(my_list: al, element: any)->al:
    new_nodo_h = {
        'info': element,
        'next': None
    }
    
    new_nodo_h['next'] = my_list['first']
    my_list['first'] = new_nodo_h
    
    if my_list['size'] == 0:
        my_list['last'] = new_nodo_h
        
    my_list['size'] += 1
    
    return my_list

def add_last(my_list: al, element: any)->al:
    new_nodo_t = {
            'info': element,
            'next': None
        }
    
    if my_list["size"] == 0:
        my_list['first'] = new_nodo_t
        my_list['last'] = new_nodo_t
    else:
        my_list['last']['next'] = new_nodo_t
        my_list['last'] = new_nodo_t
    
    my_list['size'] += 1
    
    return my_list

def size(my_list: al)->int:
    return my_list['size']

def first_element(my_list: al)->any:
    if my_list['size'] > 0:
        return my_list['first']['info']
    return "IndexError: list index out of range"

def is_empty(my_list: al)->bool:
    return my_list['size'] == 0

def last_element(my_list: al)->any:
    if my_list['size'] == 0:
        print("IndexError: list index out of range")
        return
    return my_list['last']['info']

def remove_first(my_list: al)->any:
    if my_list['size'] == 0:
        return "IndexError: list index out of range"
    removed = my_list['first']['info']
    
    my_list['first'] = my_list['first']['next']
    my_list['size'] -= 1
    
    if my_list['size'] == 0:
        my_list['last'] = None
        
    return removed 

def remove_last(my_list: al) -> any:
    if my_list['size'] == 0:
        return None

    if my_list['size'] == 1:
        removed = my_list['last']['info']
        my_list['first'] = None
        my_list['last'] = None
        my_list['size'] = 0
        return removed

    current = my_list['first']
    while current['next'] != my_list['last']:
        current = current['next']

    removed = my_list['last']['info']
    current['next'] = None
    my_list['last'] = current
    my_list['size'] -= 1

    return removed

def delete_element(my_list: al, pos: int) -> al:
    if pos < 1 or pos > my_list['size']:
        return None

    if pos == 1:
        removed = my_list['first']
        my_list['first'] = removed['next']
        my_list['size'] -= 1

        if my_list['size'] == 0:
            my_list['last'] = None

        return removed

    current = my_list['first']
    for i in range(1, pos - 1):
        current = current['next']

    removed = current['next']
    current['next'] = removed['next']

    if current['next'] is None:
        my_list['last'] = current

    my_list['size'] -= 1
    return removed

def insert_element(my_list: al, element: any, pos: int) -> al:
    if pos < 1 or pos > my_list['size'] + 1:
        return None

    if pos == 1:
        return add_first(my_list, element)

    if pos == my_list['size'] + 1:
        return add_last(my_list, element)

    new_node = {'info': element, 'next': None}

    current = my_list['first']
    for i in range(1, pos - 1):
        current = current['next']

    new_node['next'] = current['next']
    current['next'] = new_node
    my_list['size'] += 1

    return my_list
    
def change_info(my_list: al, pos: int, new_info: any)->al:
    if pos < 0 or pos >= my_list['size']:
        return "IndexError: list index out of range"
    
    current = my_list['first']
    for i in range(pos):
        current = current['next']
        
    current['info'] = new_info
    return my_list

def exchange(my_list: al, pos_1: int, pos_2: int)->al:
    if (pos_1 < 0 or pos_1 >= my_list['size']) or (pos_2 < 0 or pos_2 >= my_list['size']):
        return "IndexError: list index out of range"
    
    current = my_list['first']
    for i in range(pos_1):
        current = current['next']
    val1 = current['info']
    nodo1 = current
    
    current = my_list['first']
    for i in range(pos_2):
        current = current['next']
    val2 = current['info']
    
    nodo1['info'] = val2
    current['info'] = val1
    
    return my_list

def sub_list(my_list: al, pos_i: int, num_elements: int) -> al:
    new_sub_list = new_list()

    if pos_i < 1 or pos_i > my_list['size']:
        return new_sub_list

    current = my_list['first']
    for i in range(1, pos_i):
        current = current['next']

    count = 0
    while count < num_elements and current is not None:
        add_last(new_sub_list, current['info'])
        current = current['next']
        count += 1

    return new_sub_list