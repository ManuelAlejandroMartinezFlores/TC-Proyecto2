from itertools import combinations

def nullable_set(grammar:dict[str,list[list[str]]]) -> set[str]:
    N = set()
    new_added = True 
    while new_added:
        new_added = False
        for nonterminal, productions in grammar.items():
            if nonterminal in N:
                continue
            for prod in productions:
                is_null = True
                if len(prod) == 1 and prod[0] == 'ε':
                    new_added = True 
                    N.add(nonterminal)
                    # print(f'{nonterminal} es nulable: {prod}')
                    break
                for char in prod:
                    if char not in N:
                        is_null = False
                        break
                if is_null:
                    new_added = True
                    N.add(nonterminal)  
                    # print(f'{nonterminal} es nulable: {prod}')
                    break
    return N

def subsets(s:list[int]) -> list[set[int]]:
    S = []
    for i in range(len(s)+1):
        for comb in combinations(s, i):
            S.append(set(comb))
    return S

def modify_productions(grammar:dict[str, list[list[str]]], start:str='S') -> dict[str, list[list[str]]]:
    new_grammar = {}
    N = nullable_set(grammar)
    # print(f'Conjunto nulable: {N}')

    for nonterminal, productions in grammar.items():
        new_prods = list[list[str]]()
        for prod in productions:
            if len(prod) == 1 and prod[0] == 'ε':
                continue
            for subset in subsets([i for i, char in enumerate(prod) if char in N]):
                new_prod = [char for i, char in enumerate(prod) if i not in subset]
                if len(new_prod) == 0:
                    continue
                else:
                    new_prods.append(new_prod)
                # print(f'Modificando {nonterminal}->{prod} con subconjunto {subset}: {new_prod}')
        new_grammar[nonterminal] = new_prods

    if start in N:
        # print('**** La cadena vacía ε pertenece a la gramática ****')
        new_grammar[start].append(['ε'])
    return new_grammar



if __name__ == '__main__':
    grammar = {
        'S': [['B']],
        'B': [['b', 'B'], ['ε']],
        'Det': [['a', 'S'], ['Det', 'A']]
    }
    print(nullable_set(grammar))
    print(modify_productions(grammar))