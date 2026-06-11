nome = str(input("Digite seu nome: "))
saldo= float(input("Digite o saldo da sua conta: "))

while saldo > 0:
    print(f"Olá {nome}, seu saldo é de R${saldo:.2f}")

    saque = float(input("Digite o valor que deseja sacar: "))
    if saque <= saldo:
        saldo -= saque
        print("Saque realizado com sucesso!")
    else: 
        print("saldo insuficiente, tente um valor menor.")

    print('Saldo insuficiente, sua conta está zerada.')
    
    print(f"Você realizou um saque de R${saque:.2f}, seu saldo atual é de R${saldo:.2f}")