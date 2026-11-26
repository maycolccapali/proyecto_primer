def contar_vocales(texto):
    return sum(1 for letra in texto if letra.lower() in "aeiou")


 
 