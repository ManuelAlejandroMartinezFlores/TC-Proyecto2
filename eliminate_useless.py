def is_producing(producing:set[str], prod:list[str]) -> bool:
    for char in prod:
        if char not in producing and char.lower() != char:
            return False
    return True



def get_producing(grammar:dict[str, list[list[str]]]) -> set[str]:
    producing = set()
    new_added = True 
    while new_added:
        new_added = False
        for k in grammar.keys():
            if k in producing: 
                continue
            for prod in grammar[k]:
                if is_producing(producing, prod):
                    producing.add(k)
                    new_added = True

    return producing

def is_non_terminal(txt:str) -> bool:
    return txt != 'ε' and txt.lower() != txt

def keep_from_set(grammar:dict[str, list[list[str]]], to_keep:set[str]) -> dict[str, list[list[str]]]:
    new_grammar = {}
    for k in grammar.keys():
        if k not in to_keep:
            continue 
        new_prods = list[list[str]]()
        for prod in grammar[k]:
            produces = True
            for char in prod:
                if is_non_terminal(char) and char not in to_keep:
                    produces = False 
                    break 
            if produces:
                new_prods.append(prod)
        if len(new_prods) > 0:
            new_grammar[k] = new_prods
    return new_grammar

def delete_non_producing(grammar:dict[str, list[list[str]]]) -> dict[str, list[list[str]]]:
    return keep_from_set(grammar, get_producing(grammar))


def get_reachable(grammar:dict[str, list[list[str]]], start:str='S') -> set[str]:
    reachable = set([start])
    new_added = True 
    while new_added:
        new_added = False 
        to_add = set()
        for k in reachable:
            for prod in grammar.get(k, []):
                for char in prod:
                    if is_non_terminal(char) and char not in reachable:
                        to_add.add(char)
                        new_added = True 
        reachable.update(to_add)

    return reachable

def delete_non_reachable(grammar:dict[str, list[list[str]]], start:str='S') -> dict[str, list[list[str]]]:
    return keep_from_set(grammar, get_reachable(grammar, start))



if __name__ == '__main__':
    grammar = {
        'A': [['A', 'a'], ['B']],
        'B': [['b'], ['C'], ['B']],
        'C': [['E']]
    }
    print(get_producing(grammar))
    print(delete_non_producing(grammar))
    print(get_reachable(grammar, 'A'))
    print(delete_non_reachable(grammar, 'A'))
