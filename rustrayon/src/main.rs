use rayon::prelude::*;
use std::time::Instant;

fn main() {
    //Criar um vetor de números de 1 a 10.000.000
    let numbers: Vec<i32> = (1..=10_000_000).collect();

    let start = Instant::now(); //Mede o tempo para calcular a soma dos quadrados
    
    let sum_of_squares:i128 = numbers.par_iter()  //Usar Rayon para calcular a soma dos números quadraos em paralelo
        .map(|&x| (x as i128) * (x as i128)) // Calcular o quadrado de cada número
        .sum(); // Somar os quadrados
    let elapsed = start.elapsed(); //Calcular o tempo gasto
    println!("Tempo gasto para calcular a soma dos quadrados: {:.2?}", elapsed);    
    println!("Soma os quadrados: {}", sum_of_squares);

    let start_even = Instant::now(); //Mede o tempo para filtrar os números pares
    //Filtrar os números pares em paralelo e coletar em um novo vetor
    let even_numbers: Vec<i32> = numbers.par_iter()
        .filter(|&&x| x % 2 == 0) // Filtrar os números pares
        .cloned() // Clonar os valores para o novo vetor
        .collect(); // Coletar em um novo vetor
    let elapsed_even = start_even.elapsed(); //Calcular o tempo gasto
    println!("Tempo gasto para filtrar os números pares: {:.2?}", elapsed_even);
    println!("Quantidade de números pares: {}", even_numbers.len());
}