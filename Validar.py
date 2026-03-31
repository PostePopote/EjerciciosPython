"""Validador de contraseña:
Solicita al usuario que cree una contraseña.
Verifica si la contraseña cumple con los siguientes criterios:
Tiene al menos 8 caracteres de longitud.
Contiene al menos una letra mayúscula y una letra minúscula.
Tiene al menos un número.
Tiene al menos un carácter especial (por ejemplo, !, @, #, $, %, etc.).
Informa al usuario si la contraseña es válida o no."""

import os
os.system("cls")

# Le digo los requisitos al usuario y le dejo ingresar la contraseña
print("Los requisitos para que se valide sontener minimo 8 de longitud, una mayúscula, minuscula y caracter especial")
contra = input("Debe crear una contraseña: ")

# Esto inicia en falso y en el for cambiaran a True si cumplen con la condicion
mayus = False
minus = False
especial = False

# En este for se recorre la contraseña y se va comprobando si la contraseña en algun slot tiene dicha condicion
for c in contra:
    if c.isupper():
        mayus = True
    elif c.islower():
        minus = True
    elif c in "!@#$%&/()=¿?¡":
        especial = True

# Si todo esta en en True y cumple con la longitud se le dira al usuario que la contraseña es valida
# Si la contraseña no cumple una condicion se le dira que es invalida y que no cumple requisitos
if len(contra) >= 8 and mayus and minus and especial:
    print("Tu contraseña es segura, validada")
else:
    print("Tu contraseña no cumple con alguno de los requisitos")