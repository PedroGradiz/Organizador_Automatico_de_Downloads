# 🗂️ Organizador de Pastas com Tkinter
Um organizador de arquivos e pastas em Python com interface gráfica em Tkinter, que separa automaticamente os arquivos por categoria (extensão) e move pastas antigas para uma pasta "Outros", tratando nomes duplicados de forma segura.

## ✨ Funcionalidades
📁 Organização automática por categorias padrão:

- Documentos: `.pdf`, `.docx`, `.txt`, `.xlsx`, `.pptx`

- Imagens: `.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp`

- Vídeos: `.mp4`, `.mkv`, `.avi`, `.mov`

- Projetos: `.py`, `.js`, `.html`, `.css`, `.java`, `.c`, `.cpp`

- Comprimidos: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`

- Música: `.mp3`, `.wav`, `.flac`


- 📦 Move pastas antigas (não padrão) para a pasta Outros.

- 🔄 Renomeia automaticamente arquivos e pastas duplicados (_1, _2, …).

- 🎨 Permite criar novas categorias e extensões pela interface gráfica.

- 🖥️ Interface simples e intuitiva usando Tkinter.


## 🛠️ Instalação

1- Certifique-se de ter Python 3 instalado:
```bash
python --version
```

2- Instale dependências (Tkinter já vem com Python na maioria dos sistemas):
```bash
pip install tk
```
3- Clone este repositório:
```bash
git clone <(https://github.com/PedroGradiz/Organizador_Automatico_de_Downloads)>
```
## 🚀 Uso
### Método 1 — Executar com Python

Execute o script diretamente:
```bash
python organizador.py
```
### Método 2 — Usar o executável .bat (Windows)

Para facilitar a execução, o projeto inclui um arquivo `executavel.bat` .

1- Basta dar duplo clique no arquivo:
```bash
executavel.bat
```
2- O programa abrirá automaticamente com a interface gráfica.

### Interface do programa

1-Clique em Escolher Pasta para selecionar a pasta que deseja organizar.

2- Clique em Configurar Tipos para adicionar novas categorias.

3- Clique em Organizar Arquivos e Pastas para iniciar a organização.

## 👀 Antes e Depois

### Antes da organização:



📁 Downloads/
│

├── AutoMessenger-main/

├── foto.jpg

├── relatório.pdf

└──música.mp3



### Depois da organização:

📁Downloads/

├─ Documentos/

│  └─ relatório.pdf

├─ Imagens/

│  └─ foto.jpg

├─ Musica/

│  └─ música.mp3

├─ Outros/

│  └─ AutoMessenger-main/



# 👨‍💻 AUTHOR

Project developed by Pedro Gradiz

📅 Year: 2026

# 🌟 LICENSE

This project is free for educational use.
Feel free to modify, expand, and share!
