def aula_tratamento_erros():

    print("---Desafio 1:divisão---")
    try:
        numerador = int(input("Digite o numerador:")) 
        denominador = int(input("Digite o denominador:"))
        resultado = numerador / denominador
    except ValueError:
        print("Erro: apenas numeros inteiros!")
    except ZeroDivisionError:
        print("Erro: Não pode dividir por zero!")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")
    else:  
        print(f"O resultado da divisão é: {resultado}")
    finally:
        print("---Fim da divisão---")
        aula_tratamento_erros()
        ...
