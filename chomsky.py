def is_non_terminal(txt:str) -> bool:
    return txt.lower() != txt

def new_non_terminals(grammar:dict[str, list[list[str]]]) -> dict[str, list[list[str]]]:
    terminals_transformed = set()
    new_grammar = {}
    for k in grammar.keys():
        new_prods = list[list[str]]()
        for prod in grammar[k]:
            if len(prod) == 1:
                new_prods.append(prod)
                continue
            new_prod = list[str]()
            for char in prod:
                if is_non_terminal(char):
                    new_prod.append(char)
                    continue
                if char not in terminals_transformed:
                    terminals_transformed.add(char)
                    new_grammar[f"N{char}"] = [char]
                new_prod.append(f"N{char}")
            new_prods.append(new_prod)
        if len(new_prods) > 0:
            new_grammar[k] = new_prods
    return new_grammar

def split_non_terminals(grammar:dict[str, list[list[str]]], cnt:int=0) -> dict[str, list[list[str]]]:
    new_added = True 
    new_grammar = {}
    while new_added:
        new_added = False
        for k in grammar.keys():
            new_prods = list[list[str]]()
            for prod in grammar[k]:
                if len(prod) < 3:
                    new_prods.append(prod)
                    continue
                new_prods.append([prod[0], f"Z{cnt}"])
                new_grammar[f"Z{cnt}"] = [prod[1:]]
                new_added = True 
                cnt += 1

            new_grammar[k] = new_prods

        grammar = new_grammar
        new_grammar = {}
            
    return grammar



if __name__ == '__main__':
    grammar = {
        'A': [['A', 'a', 'B'], ['B', 'b']],
        'B': [['b'], ['C', 'c']],
        'C': [['c']]
    }
    new_terminals=(new_non_terminals(grammar))
    print(new_terminals)
    print(split_non_terminals(new_terminals))