
#pyautogui.click -> # clicar em algum lugar da tela
#pyautogui.write -> # escrever algo  na tela
#pyautogui.press -> # apertar alguma tecla do teclado        
#pyautogui.hotkey -> # apertar uma combinação de teclas do teclado
#pyautogui.sleep -> # esperar alguns segundos
#pyautogui.position -> # descobrir a posição do mouse na tela
#pyautogui.alert -> # mostrar uma mensagem na tela
#pyautogui.confirm -> # mostrar uma mensagem com opções de confirmação
#pyautogui.prompt -> # mostrar uma mensagem pedindo um valor ao usuário

# bibliotecas = pacotes de códigos prontos que podemos usar no nosso programa
# pip install pyautogui

# passo a passo do meu programa

# passo 2: Fazer login com usuário e senha
# passo 3: Abrir a base de dados
# passo 4: cadastrar o primeiro produto
# passo 5:  repetir o passo 4 até acabar a lista de produtos 
   
import pyautogui
import time

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
email="gabrielcdn0077@gmail.com"

# passo 1: Entrar no sistema da empresa
#abriria o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")


pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3)


# passo 2: Fazer login com usuário e senha

pyautogui.click(x=609, y=378) # clicar no campo de usuário
pyautogui.write(email) # screver o usuário
pyautogui.press("tab") # ir para o campo de senha
pyautogui.write("Hashtag@123") # escrever a senha
pyautogui.press("tab") # ir para o botão de entrar
pyautogui.press("enter") # apertar o botão de entrar
time.sleep(2)


# passo 3: Abrir a base de dados
import pandas

tabela = pandas.read_csv("produtos.csv")

for linha in tabela.index:

    # passo 4: cadastrar o primeiro produto
    pyautogui.click(x=404, y=264) 
    codigo = tabela.loc[linha, "codigo"] # clicar no menu de produtos
    pyautogui.write(codigo) # escrever o nome do arquivo
    pyautogui.press("tab") # ir para o próximo campo


    # Marca
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab") # ir para o próximo campo

    # Tipo
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write("tipo")
    pyautogui.press("tab") # ir para o próximo campo

    # Categoria
    categoria = tabela.loc[linha, "categoria"]
    pyautogui.write("categoria")
    pyautogui.press("tab") # ir para o próximo campo

    # Preço Unitário
    preco_unitario = tabela.loc[linha, "preco_unitario"]
    pyautogui.write(str(preco_unitario))
    pyautogui.press("tab") # ir para o próximo campo

    # Custo
    custo = tabela.loc[linha, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab") # ir para o próximo campo

    # Obs
    obs = tabela.loc[linha, "obs"]
    if obs != "nan":
        pyautogui.write(str(obs))
    pyautogui.press("tab")
    pyautogui.press("enter") # ir para o próximo campo

    pyautogui.scroll(5000)