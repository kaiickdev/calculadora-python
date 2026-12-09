continuar = "sim"
while continuar == "sim":

  numero1 = float(input("Insira seu primeiro número: "))
  numero2 = float(input("Insira seu segundo número: "))

  print("Qual operação gostaria de realizar: ")
  print("1 - Soma")
  print("2 - Subtração")
  print("3 - Multiplicação")
  print("4 - Divisão")

  operacao = input("Digite o número da operação desejada: ")

  while operacao not in ("1", "2", "3", "4"):
      print("Erro! Escolha novamente dentro das opções oferecidas")
      operacao = input("Digite o número da operação Desejada: ")
  if operacao == "1":
    resultado = numero1 + numero2
    print(f"Resultado da soma: {resultado}")
  elif operacao == "2":
    resultado = numero1 - numero2
    print(f"Resultado da subtração: {resultado}")
  elif operacao == "3":
    resultado = numero1*numero2
    print(f"Resultado da multiplicação: {resultado}")
  elif operacao == "4":
    while numero2 == 0:
      print("Erro! não é possível dividir por zero")
      numero2 = float(input("Insira seu segundo número : "))
    resultado = numero1/numero2
    print(f"Resultado da divisão: {resultado}")
  continuar = input("Deseja fazer outra conta? (Sim/Não): ").lower()
