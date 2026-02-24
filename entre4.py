while True:
    print("Digite sua idade:")

    try:
        idade = int(input())

        if idade < 0 or idade >= 126: 
            print("Idade inválida. Tente novamente.")
        else:
            break

    except ValueError:
        print("Por favor, digite apenas números inteiros.")


print(f"Idade registrada: {idade}")
