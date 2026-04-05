fn main() {
    //Define duas variaveis e calcula a soma 
    let a = 10;
    let b = 20;
    let sum = a + b;

    //Exibe o resultado
    println!("A soma de {} e {} é {}", a, b, sum);
}
//rust-gdb target/debug/calc
//(gdb) break main
//(gdb) run
//(gdb) print a
//(gdb) print b
//(gdb) print sum   
