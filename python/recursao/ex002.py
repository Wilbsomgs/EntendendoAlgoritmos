import os 

# Usando recursão para exibir pastas 
def escanear_pastas(pasta_inicial, pasta = '', nivel = 0):
    caminho = os.path.join(pasta_inicial, pasta)
    if not os.path.isdir(caminho):
        return

    arquivos = os.listdir(caminho)

    for  arquivo in arquivos: 
        print('\t' * nivel, arquivo)
        escanear_pastas(caminho, arquivo, nivel + 1)

caminho = r"C:\Users\Will\Desktop\Cursos"
escanear_pastas(caminho)

# # escanear_pastas(caminho),
# def escanear_pastas(caminho_atual):
#     # Lista tudo o que está na pasta atual
#     for item in os.listdir(caminho_atual):
#         # Cria o caminho completo (Ex: C:\Cursos\Python)
#         caminho_completo = os.path.join(caminho_atual, item)
#         print(caminho_completo)

#         # Só chama a recursão se o item for uma pasta
#         if os.path.isdir(caminho_completo):
#             escanear_pastas(caminho_completo)

# caminho = r"C:\Users\Will\Desktop\Cursos"
# escanear_pastas(caminho)
