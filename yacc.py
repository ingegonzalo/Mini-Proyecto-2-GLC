import ply.yacc as yacc
from lexer import tokens

# El inicio del archivo
def p_inicio(p):
    '''inicio : LBRACKET registros RBRACKET'''
    # Agregamos el encabezado que pediste
    encabezado = "id, nombre, correo, dirección{calle, estado}\n"
    p[0] = encabezado + p[2]

def p_registros(p):
    '''registros : objeto
                 | objeto COMMA registros'''
    if len(p) == 2:
        p[0] = p[1]
    else:
        p[0] = p[1] + "\n" + p[3]

# Formateo del objeto principal y objetos anidados
def p_objeto(p):
    '''objeto : LBRACE miembros RBRACE'''
    # Si el objeto está dentro de otro (anidado), lo encerramos en {}
    # Si es el objeto principal, solo pasamos los miembros
    p[0] = f"{{{p[2]}}}"

# Manejo de la lista de miembros
def p_miembros(p):
    '''miembros : par
                | par COMMA miembros'''
    if len(p) == 2:
        p[0] = p[1]
    else:
        # Separamos los valores de los campos con una coma y espacio
        p[0] = f"{p[1]}, {p[3]}"

def p_par(p):
    '''par : STRING COLON valor'''
    # Para cumplir con tu formato, omitimos la 'llave' y solo pasamos el 'valor'
    # Si el valor ya viene con llaves (porque es un objeto anidado), se pasa tal cual
    p[0] = p[3]

def p_valor(p):
    '''valor : STRING
             | NUMBER
             | objeto'''
    p[0] = p[1]

def p_error(p):
    if p:
        print(f"Error de sintaxis en '{p.value}'")
    else:
        print("Fin de archivo inesperado")

parser = yacc.yacc()

# --- Lógica de Lectura y Escritura ---
try:
    with open("input.json", "r", encoding="utf-8") as f:
        contenido = f.read()
    
    resultado_final = parser.parse(contenido)
    
    # Limpiamos un poco el formato: los objetos principales no deben llevar llaves externas
    # pero los anidados sí. Esta lógica la manejamos en p_objeto y aquí refinamos.
    lineas = resultado_final.split('\n')
    salida_limpia = []
    for i, linea in enumerate(lineas):
        if i == 0: # Encabezado
            salida_limpia.append(linea)
        else:
            # Quitamos la llave inicial y final que pone p_objeto al registro principal
            salida_limpia.append(linea[1:-1])

    with open("archivo_salida.txt", "w", encoding="utf-8") as f_out:
        f_out.write("\n".join(salida_limpia))
        
    print("Archivo generado exitosamente en 'archivo_salida.txt'")

except Exception as e:
    print(f"Error: {e}")