# 🛍️ Loja Virtual em Python

Projeto pessoal desenvolvido em **Python** para praticar conceitos de **Programação Orientada a Objetos (POO)** por meio da criação de um sistema simples de loja virtual de roupas.

## 🎯 Objetivo

Desenvolver um sistema que simula uma loja virtual, permitindo cadastrar diferentes tipos de roupas, gerenciar produtos no carrinho de compras e calcular o valor final da compra com aplicação de descontos específicos.

## ⚙️ Funcionalidades

- Cadastro e criação de diferentes tipos de roupas: camisetas, calças e vestidos.
- Adição de produtos ao carrinho.
- Remoção de produtos do carrinho.
- Cálculo do preço final de cada produto.
- Aplicação de descontos específicos por produto.
- Cálculo do valor total da compra.
- Exibição do resumo dos produtos adicionados ao carrinho.

## 📚 Conceitos aplicados

Durante o desenvolvimento, foram praticados conceitos fundamentais de POO:

- **Classes e objetos:** representação dos produtos e do carrinho por meio de classes.
- **Herança:** reutilização de atributos e métodos entre classes.
- **Polimorfismo:** implementação do método `calcular_preco_final()` com comportamentos específicos para cada tipo de roupa.
- **Agregação:** relacionamento entre o carrinho e os produtos adicionados.

## 📁 Estrutura do projeto

```text
Loja Virtual/
│
├── produto.py
├── roupa.py
├── carrinho.py
└── main.py
```

| Arquivo | Descrição |
|---|---|
| `produto.py` | Contém a classe base Produto. |
| `roupa.py` | Define a classe Roupa e suas classes derivadas. |
| `carrinho.py` | Gerencia os produtos e os cálculos da compra. |
| `main.py` | Responsável pela execução do sistema. |

## 🛠️ Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Programação Orientada a Objetos

## ▶️ Como executar

**1. Clone o repositório:**

```bash
git clone URL_DO_REPOSITORIO
```

**2. Acesse a pasta do projeto:**

```bash
cd "Loja Virtual"
```

**3. Execute o arquivo principal:**

```bash
python main.py
```

## 🚀 Aprendizados

O desenvolvimento deste projeto proporcionou a oportunidade de colocar em prática conceitos de Programação Orientada a Objetos, explorando a criação e organização de classes, reutilização de código e relacionamento entre diferentes objetos.

Além disso, foi possível trabalhar a estruturação de um projeto em Python, dividindo responsabilidades entre arquivos e desenvolvendo uma aplicação com funcionalidades integradas.

---

*Projeto desenvolvido para fins de estudo e aprendizado.*
