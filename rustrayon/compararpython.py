def sum_of_squares(numbers):
        #Calcular a soma dos quadrados usando uma expressão geradora para evitar criar uma lista completa na memória
        return sum(x * x for x in numbers)

def find_even_count(numbers):
        #Contar quantos números são pares usando uma expressão geradora
        return [x for x in numbers if x % 2 == 0]

def main():
    numbers = list(range(1, 1_000_001))

    # Calcular a soma dos quadrados
    sum_squares = sum_of_squares(numbers)
    print("Soma dos quadrados:", sum_squares)

    # Contar quantos números são pares
    even_numbers = find_even_count(numbers)
    print("Quantidade de números pares:", len(even_numbers))

if __name__ == "__main__":    main()
