# Lista de passo a passo do script Python:
# Passo 1: Entrar no 'sistema da empresa'
# Passo 2: Fazer login
# Passo 3: Abrir base de dados
# Passo 4: Cadastrar 1 produto

# Passo 5: Repetir o passo 4 até acabar a lista de produtos
# (Libraries) Bibliotecas: pyautogui, pandas, openpyxl (usado para mexer com Excel)
# DICA: Para dar STOP na AUTOMAÇÃO colocar ponteiro do mouse no extremo superior esquerdo da tela

import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 0.5

link = "https://dpl.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1: Entrar no 'sistema da empresa'
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(0.5)
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(0.5)
pyautogui.write(link)
pyautogui.press("enter")


# Fazer uma pausa maior para aumentar a garantia do carregamento do website
time.sleep(2.5)


# Passo 2: Fazer login
pyautogui.click(x=674, y=477)
pyautogui.write("useremail@gmail.com")

pyautogui.press("tab") # passa para o campo de baixo
pyautogui.write("senha-secreta-de-teste")

pyautogui.press("tab") # seleciona o item de baixo (botão) 
pyautogui.press("enter")


# Pausa para acessar o site após login
time.sleep(3.5)


# Passo 3: Abrir base de dados
tabela = pd.read_csv("produtos.csv")


# Passo 4: Cadastrar 1 produto
# AND
# # Passo 5: Repetir o passo 4 até acabar a lista de produtos

for linha in tabela.index:      # 'tabela.index' retrona uma lista de linhas da tabela

    # codigo
    pyautogui.click(x=682, y=301)
    codigo = str(tabela.loc[linha, "codigo"])   # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    pyautogui.write(codigo)
    pyautogui.press("tab")

    # marca
    marca = str(tabela.loc[linha, "marca"])     # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    pyautogui.write(marca)
    pyautogui.press("tab")

    # tipo
    tipo = str(tabela.loc[linha, "tipo"])       # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    pyautogui.write(tipo)
    pyautogui.press("tab")

    # categoria
    categoria = str(tabela.loc[linha, "categoria"]) # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    pyautogui.write(categoria)
    pyautogui.press("tab")

    # preco
    preco = str(tabela.loc[linha, "preco_unitario"])     # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    pyautogui.write(preco)
    pyautogui.press("tab")

    # custo
    custo = str(tabela.loc[linha, "custo"])     # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    pyautogui.write(custo)
    pyautogui.press("tab")

    # obs
    obs = str(tabela.loc[linha, "obs"])         # Transformar tudo em 'str' pq o pyautogui 'write' só escreve textos/strings
    if obs != "nan":                            # Caso NÃO haja 'observação' será 'nan' E caso seja 'nan', não irá preencher esse campo formulário
        pyautogui.write(obs)
    pyautogui.press("tab")

    # Ativa o botão de envio no final do formulário
    pyautogui.press("enter")

    # volta para o topo da tela
    time.sleep(0.1)
    pyautogui.scroll(2000)        # valor '+' é para cima E '-' é para baixo

print("\n\n -_-_-_-_ ACABOU! -_-_-_-_ \n")