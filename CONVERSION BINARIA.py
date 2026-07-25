#el simbolo de (%) es el operador de modulo, sirve para que en ves del resultado de la division
#nos de el residuo
print("Digite el numero a decodificar")
Nde = int(input())
binario = ""
while Nde > 0:
        residuo = Nde % 2
        binario = str(residuo) + binario
        Nde = Nde // 2
        
print(f"Su numero en binario es {binario}") 
      