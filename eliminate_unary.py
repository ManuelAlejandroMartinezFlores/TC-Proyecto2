

EPSILON = 'ε'

def is_non_terminal(txt:str) -> bool:
    return txt.lower() != txt


def sustitute_unary(grammar:dict[str, list[list[str]]]) -> dict[str, list[list[str]]]:
    new_added = False
    for k in grammar.keys():
        new_prods = list[list[str]]()
        for prod in grammar[k]:
            if len(prod) == 1 and prod[0] == k: 
                continue
            if len(prod) == 1 and is_non_terminal(prod[0]):
                for p in grammar.get(prod[0], []):
                    if len(p) == 1 and p[0] == prod[0]:
                        continue 
                    new_prods.append(p)
                    new_added = True 
            else:
                new_prods.append(prod)
        grammar[k] = new_prods
    if new_added:
        # print(grammar)
        return sustitute_unary(grammar)
    return grammar



if __name__ == '__main__':
    grammar = {
        'A': [['A', 'a'], ['B']],
        'B': [['b'], ['C'], ['B']],
        'C': [['c']]
    }
    print(sustitute_unary(grammar))
