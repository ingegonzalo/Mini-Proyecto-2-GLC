import ply.lex as lex

tokens = (
    'LBRACE', 'RBRACE', 
    'LBRACKET', 'RBRACKET', 
    'COLON', 'COMMA', 
    'STRING', 'NUMBER'
)

t_LBRACE   = r'\{'
t_RBRACE   = r'\}'
t_LBRACKET = r'\['
t_RBRACKET = r'\]'
t_COLON    = r':'
t_COMMA    = r','

def t_STRING(t):
    r'\"([^\\\"]|\\.)*\"'
    t.value = t.value[1:-1] 
    return t

def t_NUMBER(t):
    r'-?\d+(\.\d+)?'
    t.value = t.value
    return t

t_ignore = " \t\n"

def t_error(t):
    print(f"Carácter ilegal: {t.value[0]}")
    t.lexer.skip(1)

lexer = lex.lex()