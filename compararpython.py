#def sum_of_squares(numbers):
        #Calcular a soma dos quadrados usando uma expressão geradora para evitar criar uma lista completa na memória
#        return sum(x * x for x in numbers)

#def find_even_count(numbers):
        #Contar quantos números são pares usando uma expressão geradora
#        return [x for x in numbers if x % 2 == 0]
import time

def main():
    numbers = list(range(1, 10_000_001))

    start = time.perf_counter()
    sum_of_squares = sum(x * x for x in numbers)
    elapsed = time.perf_counter() - start
    print("Soma dos quadrados:", sum_of_squares)
    print("Tempo gasto para calcular a soma dos quadrados: {:.3f}segundos".format(elapsed))
    

   #Mede o tempo para filtrar os números pares
    start_even = time.perf_counter()
    even_numbers = [x for x in numbers if x % 2 == 0]
    elapsed_even = time.perf_counter() - start_even
    print("Quantidade de números pares:", len(even_numbers))
    print("Tempo gasto para filtrar os números pares: {:.3f} segundos".format(elapsed_even))

if __name__ == "__main__":    main()  

###Calculo com time para medir o tempo gasto para calcular a soma dos quadrados e filtrar os números pares.
