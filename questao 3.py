vetor = [0]*8


for i in range(8):
    vetor[i] = int(input(f"Digite o valor da posição {i}: "))


x = int(input("Digite a posição X: "))
y = int(input("Digite a posição Y: "))


soma = vetor[x] + vetor[y]

print("Soma =", soma)
