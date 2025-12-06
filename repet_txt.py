# Vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes indicado pelo usuário.

texto = input("Digite uma string: ")
vezes = int(input("Digite um número inteiro: "))    

resultado = (texto +" ") * vezes
print("Resultado:", resultado)