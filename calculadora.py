continuar = "sim"
while continuar == "sim":

  while True:
    try:
      numero1 = float(input("Insira seu primeiro número: "))
      break
    except ValueError:
      print("Erro! Digite apenas números válidos.")

  while True:
    try:
      numero2 = float(input("Insira seu segundo número: "))
      break
    except ValueError:
      print("Erro! Digite apenas números válidos.")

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
      while True:
        try:
          numero2 = float(input("Insira seu segundo número : "))
          break
        except ValueError:
          print("Erro! Digite apenas números válidos.")
    resultado = numero1/numero2
    print(f"Resultado da divisão: {resultado}")

  continuar = input("Deseja fazer outra conta? (Sim/Não): ").lower()