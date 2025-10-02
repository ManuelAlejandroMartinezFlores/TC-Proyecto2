from eliminate_epsilon import modify_productions
from eliminate_unary import sustitute_unary
from eliminate_useless import delete_non_producing, delete_non_reachable
from chomsky import new_non_terminals, split_non_terminals
from cyk import parse_cyk

from time import time

def format_grammar(grammar:dict[str, list[list[str]]]) -> str:
    return '\n'.join([f'{k}\t->\t{' | '.join([' '.join(prod) for prod in grammar[k]])}' for k in grammar.keys()])

def read_grammar(line:str) -> tuple[str, list[list[str]]]:
    key, prods = line.split('->')
    return key.strip(), [prod.strip().split(' ') for prod in prods.split('|')]

if __name__ == '__main__':
    filename = input('nombre del archivo: ')
    try:
        with open(filename, 'r') as file:
            grammar = {}
            start = ''
            for line_num, line in enumerate(file, 1):
                if line:  
                    key, prods = read_grammar(line.strip())
                    grammar[key] = prods 
                    if line_num == 1:
                        start = key
            T = time()
            print(f'Gramatica, símbolo inicial: {start}')
            print(format_grammar(grammar))
            print('*'*80)
            non_epsilon = modify_productions(grammar, start)
            print('Sin transiciones epsilon')
            print(format_grammar(non_epsilon))
            print('*'*80)
            non_unary = sustitute_unary(non_epsilon)
            print('Sin producciones unarias')
            print(format_grammar(non_epsilon))
            print('*'*80)
            producing = delete_non_producing(non_unary)
            print('Solo símbolos que producen')
            print(format_grammar(producing))
            print('*'*80)
            reachable = delete_non_reachable(producing, start)
            print('Solo símbolos alcanzables')
            print(format_grammar(reachable))
            print('*'*80)
            new_terminals = new_non_terminals(reachable)
            print('Terminales nuevos')
            print(format_grammar(new_terminals))
            print('*'*80)
            splitted = split_non_terminals(new_terminals)
            print('Forma normal de Chomsky')
            print(format_grammar(splitted))
            print('*'*80)
            print(f'Se simplifico la gramatica en {(time() - T)*1e3:.4f} ms')
            while True:
                try:
                    w = input('Enunciado: ').strip()
                    T = time()
                    check, tree = parse_cyk(splitted, [char for char in w.split(' ')], start)
                    print('Si' if check else 'No')
                    print(f'Se verifico en {(time() - T)*1e3:.4f} ms')
                    print(tree)  
                except KeyboardInterrupt:
                    break
    except Exception as e:
        print(f'Error {e}')
    
