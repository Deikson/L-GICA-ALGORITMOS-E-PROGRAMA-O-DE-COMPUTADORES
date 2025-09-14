saida = ""
resultado = ""


def adicao(a,b):
    a + b

def subtracao(a,b):
    a-b

def multiplicacao(a,b):
    a*b

def divisao(a,b):
     if(a == 0 or b == 0):
        print("Não foi possível realizar a divisão por 0")
     else:
        a/b
    

def calculadora(a,b,operadores):
    if(operadores == "+"):
        adicao(a,b)
        resultado = (a+b)
    if(operadores == "-"):
        subtracao(a,b)
        resultado = (a-b)
    if(operadores == "*"):
        multiplicacao(a,b)
        resultado  = (a*b)
    if(operadores == "/"):
        if(a == 0 or b == 0):
            print("Não foi possível realizar a divisão por 0")
            return
        else:
            divisao(a,b)
            resultado = (a/b)
        
  
   
    print("Resultado da operação: " , resultado)
    
 
while(saida.lower() != "n" ):
    a = int(input("digite um numero: "))
    b = int(input("digite mais um numero: "))
    operadores = input("escolha uma operação: +,-,/,* ")
    calculadora(a,b,operadores)
    print("Deseja continuar executando o programa ?")
    saida = input("Escolha S ou N: ")
   
   