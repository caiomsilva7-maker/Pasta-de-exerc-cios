import os
from dataclasses import dataclass
os.system('cls')

@dataclass
class livraria:
    nome: str
    categoria: str
    autor: str
    preço: float
    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Categoria: {self.categoria}')
        print(f'Autor: {self.autor}')
        print(f'Preço: R${self.preço:.2f}\n')
QUANTIDADE_LIVROS = 3
lista_livros = []
print('= Solicitando dados =')
for i in range(QUANTIDADE_LIVROS):
    novo_livro = livraria(
        nome=input('Digite o nome do livro: '),
        categoria=input('Digite a categoria do livro: '),
        autor=input('Digite o autor do livro: '),
        preço=float(input('Digite o preço do livro: R$'))
    )
    print('')
    lista_livros.append(novo_livro)
print('= Salvando dados =')
with open('catalogo_livros.csv', 'a', encoding='utf-8') as arquivo:
    for livro in lista_livros:
        arquivo.write(f'{livro.nome}, {livro.categoria}, {livro.autor}, R${livro.preço:.2f}\n')
    print('Salvo com sucesso!')
