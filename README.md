# ☕ Coffee Machine – Python Project

Este é um projeto simples de máquina de café feito em Python, baseado em um desafio didático. O programa simula o funcionamento de uma máquina de café que aceita moedas, verifica ingredientes disponíveis e prepara diferentes tipos de café.

## 🔧 Funcionalidades

- Escolha entre **espresso**, **latte** ou **cappuccino**
- Verificação automática de ingredientes antes do preparo
- Processamento de moedas (quarters, dimes, nickels, pennies)
- Troco automático caso o valor inserido seja maior que o necessário
- Comando `report` para visualizar o estado atual da máquina
- Comando `off` para desligar a máquina

## 🧱 Estrutura do Projeto

O projeto é dividido em dois arquivos principais:

- `main.py` – Contém a lógica principal da máquina de café
- `data.py` – Armazena os dados da máquina: ingredientes e cardápio

Exemplo de `data.py` esperado:

```python
# data.py

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
