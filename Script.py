import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

# Tipos de arquivo padrão
tipos = {
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Imagens": [".png", ".jpg", ".jpeg", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Projetos": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp"],
    "Comprimidos": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Musica": [".mp3", ".wav", ".flac"]
}

# Pastas padrão criadas pelo organizador
pastas_padrao = ["Documentos", "Imagens", "Videos", "Projetos", "Comprimidos", "Musica", "Outros"]

outras = "Outros"
pasta_selecionada = os.path.expanduser("~/Downloads")

# Função para gerar caminho único se já existir
def caminho_unico(destino):
    base = destino
    contador = 1
    while os.path.exists(destino):
        destino = f"{base}_{contador}"
        contador += 1
    return destino

# Escolher pasta
def escolher_pasta():
    global pasta_selecionada
    pasta = filedialog.askdirectory(initialdir=pasta_selecionada)
    if pasta:
        pasta_selecionada = pasta
        label_pasta.config(text=f"Pasta: {pasta_selecionada}")

# Configurar tipos
def configurar_tipos():
    global tipos
    categoria = simpledialog.askstring("Categoria", "Nome da categoria (ex: Documentos):")
    if not categoria:
        return
    extensoes = simpledialog.askstring("Extensões", "Digite as extensões separadas por vírgula (ex: .pdf,.docx):")
    if not extensoes:
        return
    tipos[categoria] = [ext.strip() for ext in extensoes.split(",")]
    messagebox.showinfo("Configuração", f"Categoria '{categoria}' configurada com extensões {tipos[categoria]}")

# Organizar arquivos e pastas antigas
def organizar():
    global pasta_selecionada
    pasta_outras = os.path.join(pasta_selecionada, outras)
    if not os.path.exists(pasta_outras):
        os.makedirs(pasta_outras)

    movidos = []

    # Percorrer itens diretamente na pasta selecionada
    for item in os.listdir(pasta_selecionada):
        caminho = os.path.join(pasta_selecionada, item)

        # Se for arquivo, organizar por tipo
        if os.path.isfile(caminho):
            movido = False
            nome, extensao = os.path.splitext(item)
            for categoria, extensoes in tipos.items():
                if extensao.lower() in extensoes:
                    destino = os.path.join(pasta_selecionada, categoria)
                    if not os.path.exists(destino):
                        os.makedirs(destino)
                    destino_final = caminho_unico(os.path.join(destino, item))
                    shutil.move(caminho, destino_final)
                    movidos.append(f"{item} → {categoria}")
                    movido = True
                    break
            if not movido:
                destino_final = caminho_unico(os.path.join(pasta_outras, item))
                shutil.move(caminho, destino_final)
                movidos.append(f"{item} → {outras}")

        # Se for pasta e não for padrão, mover para "Outros"
        elif os.path.isdir(caminho) and item not in pastas_padrao:
            destino_final = caminho_unico(os.path.join(pasta_outras, item))
            shutil.move(caminho, destino_final)
            movidos.append(f"{item} (pasta) → {outras}")

    # Atualizar lista na interface
    listbox.delete(0, tk.END)
    for m in movidos:
        listbox.insert(tk.END, m)

    messagebox.showinfo("Organizador", f"{len(movidos)} itens organizados!")

# Interface Tkinter
root = tk.Tk()
root.title("Organizador de Pastas")
root.geometry("500x450")

label_pasta = tk.Label(root, text=f"Pasta: {pasta_selecionada}", wraplength=480)
label_pasta.pack(pady=10)

btn_pasta = tk.Button(root, text="Escolher Pasta", command=escolher_pasta)
btn_pasta.pack(pady=5)

btn_config = tk.Button(root, text="Configurar Tipos", command=configurar_tipos)
btn_config.pack(pady=5)

btn_organizar = tk.Button(root, text="Organizar Arquivos e Pastas", command=organizar)
btn_organizar.pack(pady=10)

listbox = tk.Listbox(root, width=70)
listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

root.mainloop()