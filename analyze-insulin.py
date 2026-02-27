#se usa la libreria re para trabajar con expresiones regulares
import re

#abrimos el archivo de texto
with open("preproinsulin-seq.txt", "r") as f:
    
    #leemos todo el contenido del archivo
    raw_data = f.read()
    
#eliminar el ORIGIN
clean_data = re.sub(r"\bORIGING\b", "", raw_data, flags= re.IGNORECASE)

#Eliminar el terminador de registro
clean_data = clean_data.replace("//", "")

#eliminar cualquier cosa que no sea letra
clean_data = re.sub(r"[^A-Za-z]", "", clean_data)

#convertimos todo a minusculas
clean_data = clean_data.lower()

#abrir nuevamente el archivo prepoinsulin
with open("preproinsulin-seq.txt", "w") as f:
    #limpiamos el archivo
    f.write(clean_data)

#calculamos la longitud de prepoinsulina    
print("Longitud prepoinsulina =", len(clean_data))

#si la secuencia no tiene 110 caracteres nos salimos del programa
if len(clean_data) != 110:
    print("error, la secuencia no tiene 110 caracteres")
    exit()
    
    
#extraemos los primeros 24 caracteres
lsinsulin = clean_data[0:24]

#extraemos del caracter 25 al 54
bsinsulin = clean_data[24:54]

#extraemos del caracter 55 al 89
csinsulin = clean_data[54:89]

#extraemos del caracter 90 al 110
asinsulin = clean_data[89:110]

#creamos los diferentes archivos
with open("lsinsulin-seq-clean.txt", "w") as f:
    f.write(lsinsulin)
    
with open("lsinsulin-seq-clean.txt", "w") as f:
    f.write(bsinsulin)
    
with open("lsinsulin-seq-clean.txt", "w") as f:
    f.write(csinsulin)
    
with open("lsinsulin-seq-clean.txt", "w") as f:
    f.write(asinsulin)
    
    
#verificamos el tamaño de caracteres
print("linsulin =", len(lsinsulin))

print("binsulin =", len(bsinsulin))

print("cinsulin =", len(csinsulin))

print("ainsulin =", len(asinsulin))

insulin = binsulin + ainsulin
#total de insulina
print("insulina procesada = ", len(insulin))

#secuencia de la insulina
print("secuencia de la insulina = ", insulin)