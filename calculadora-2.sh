#!/bin/bash
# Calculadora simples via terminal (macOS/Linux)
echo "Digite o primeiro número:"
read num1
echo "Digite o segundo número:"
read num2
echo "Escolha a operação (+ - * /):"
read op

case "$op" in
    +) echo "Resultado: $((num1 + num2))" ;;
    -) echo "Resultado: $((num1 - num2))" ;;
    \*) echo "Resultado: $((num1 * num2))" ;;
    /)
       if [ "$num2" -eq 0 ]; then
          echo "Erro: divisão por zero não é permitida."
       else
          echo "Resultado: $((num1 / num2))"
       fi
       ;;
    *) echo "Operação inválida!" ;;
esac
