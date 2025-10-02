def find_productions(grammar:dict[str, list[list[str]]], left:set[str], right:set[str]) -> dict[str, tuple[str, str]]:
    producing = {}
    for lhs in left:
        for rhs in right:
            for k in grammar:
                for prod in grammar[k]:
                    if len(prod) == 2 and prod[0] == lhs and prod[1] == rhs:
                        producing[k] = (lhs, rhs)
    return producing 

def find_productions_terminal(grammar:dict[str, list[list[str]]], terminal:str) -> dict[str, tuple[str, str]]:
    producing = {}
    for k in grammar:
        for prod in grammar[k]:
            if len(prod) == 1 and prod[0] == terminal:
                producing[k] = (terminal, )
                break
    return producing



def parse_cyk(grammar:dict[str, list[list[str]]], w:list[str], start:str='S') -> tuple[bool, str]: 
    table = {(1, i): find_productions_terminal(grammar, t) for i, t in enumerate(w)}
    keys = {(1, i) : [] for i in range(len(w))}
    for L in range(2, len(w) + 1):
        for i in range(len(w) - L + 1):
            producing = dict[str, tuple[str, str]]()
            for k in range(1, L):
                new_productions = find_productions(grammar, set(table[(k, i)]), set(table[(L-k, i+k)]))
                if len(new_productions) > 0:
                    keys[(L, i)] = [(k, i), (L-k, i+k)]
                for t, pair in new_productions.items():
                    if t not in producing:
                        producing[t] = pair
            table[(L, i)] = producing
    if start not in table[(len(w), 0)]:
        return False, ''
    def create_tree(label:str, node:tuple[int, int]=(len(w), 0), d:int=0) -> str:
        if len(keys[node]) == 0:
            return '\t'*d + f'- {label}\n' + '\t'*(d+1) + '- ' + table[node][label][0]
        return '\t'*d + f'- {label}\n' + create_tree(table[node][label][0], keys[node][0], d+1) + '\n' + create_tree(table[node][label][1], keys[node][1], d+1) + '\n'
    
    return True, create_tree(start)





    
