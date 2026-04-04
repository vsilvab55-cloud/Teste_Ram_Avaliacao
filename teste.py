import psutil
import os
import time
from PIL import Image

def get_ram_usage():
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)

def executar_experimento(caminho_imagem, num_copias=10):
    print(f"{'Cópias (X)':<12} | {'RAM total (Y) [MB]':<20}")
    print("-" * 35)
    
    lista_de_imagens = []
    resultados_x = []
    resultados_y = []

    img_base = Image.open(caminho_imagem)
    
    for i in range(0, num_copias + 1):
        if i > 0:
            lista_de_imagens.append(img_base.copy())
        
        time.sleep(0.5)
        
        ram_atual = get_ram_usage()
        resultados_x.append(i)
        resultados_y.append(round(ram_atual, 2))
        
        print(f"{i:<12} | {resultados_y[-1]:<20}")

    print("-" * 35)
    print(f"\nDados para serem utilizados:")
    print(f"X (Eixo Independente): {resultados_x}")
    print(f"Y (Eixo Dependente): {resultados_y}")

executar_experimento("Imagem_Detalhada.jpg")