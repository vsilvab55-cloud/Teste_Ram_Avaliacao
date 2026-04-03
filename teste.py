import psutil
import os
import time
from PIL import Image

def get_ram_usage():
    """Retorna o consumo de RAM do processo atual em MB."""
    process = psutil.Process(os.getpid())
    # rss = Resident Set Size (memória física real ocupada)
    return process.memory_info().rss / (1024 * 1024)

def executar_experimento(caminho_imagem, num_copias=10):
    print(f"{'Cópias (X)':<12} | {'RAM total (Y) [MB]':<20}")
    print("-" * 35)
    
    lista_de_imagens = []
    resultados_x = []
    resultados_y = []

    # 1. Medição inicial (Overhead do sistema antes da carga)
    img_base = Image.open(caminho_imagem)
    
    for i in range(0, num_copias + 1):
        if i > 0:
            # Adiciona uma cópia da imagem na memória a cada iteração
            lista_de_imagens.append(img_base.copy())
        
        # Pequena pausa para o SO estabilizar a leitura da RAM
        time.sleep(0.5)
        
        ram_atual = get_ram_usage()
        resultados_x.append(i)
        resultados_y.append(round(ram_atual, 2))
        
        print(f"{i:<12} | {resultados_y[-1]:<20}")

    print("-" * 35)
    print(f"\nDados para o seu Artigo:")
    print(f"X (Eixo Independente): {resultados_x}")
    print(f"Y (Eixo Dependente): {resultados_y}")

# --- EXECUÇÃO ---
# Certifique-se de ter uma imagem (ex: 'foto.jpg') na mesma pasta do script
# Dica: Use uma imagem de alta resolução (4MB+) para que o degrau de RAM seja nítido
if __name__ == "__main__":
    # Substitua pelo nome de uma imagem que você tenha
    caminho = "Imagem_Detalhada.jpg" 
    
    if os.path.exists(caminho):
        executar_experimento(caminho)
    else:
        print(f"Erro: Arquivo '{caminho}' não encontrado.")