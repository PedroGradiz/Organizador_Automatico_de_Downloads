
🗂️ Organizador de Pastas com Tkinter

Um script em Python que organiza arquivos e pastas automaticamente, movendo arquivos para pastas específicas de acordo com suas extensões e pastas antigas para uma pasta Outros. Inclui interface gráfica com Tkinter e tratamento automático de nomes duplicados.

✨ Funcionalidades

📁 Organiza arquivos por categorias padrão:

Documentos: .pdf, .docx, .txt, .xlsx, .pptx

Imagens: .png, .jpg, .jpeg, .gif, .bmp

Vídeos: .mp4, .mkv, .avi, .mov

Projetos: .py, .js, .html, .css, .java, .c, .cpp

Comprimidos: .zip, .rar, .7z, .tar, .gz

Música: .mp3, .wav, .flac

📦 Move pastas antigas (não padrão) para a pasta Outros.

🔄 Renomeia automaticamente arquivos e pastas duplicados (_1, _2, …) para evitar erros.

🎨 Permite criar novas categorias e extensões via interface gráfica.

🖥️ Interface simples e intuitiva com Tkinter.

🛠️ Instalação

Certifique-se de ter Python 3 instalado:

python --version

Instale dependências (Tkinter já vem com Python na maioria dos sistemas):

pip install tk

Clone este repositório:

git clone <URL_DO_REPOSITORIO>
🚀 Uso

Execute o script:

python organizador.py

Na interface gráfica:

Clique em Escolher Pasta para selecionar a pasta que deseja organizar.

Clique em Configurar Tipos para adicionar novas categorias ou extensões.

Clique em Organizar Arquivos e Pastas para executar a organização.

Verifique a lista de itens movidos na interface.

👀 Antes e Depois

Antes da organização:

Downloads/
├─ AutoMessenger-main/
├─ foto.jpg
├─ relatório.pdf
├─ música.mp3

Depois da organização:

Downloads/
├─ Documentos/
│  └─ relatório.pdf
├─ Imagens/
│  └─ foto.jpg
├─ Musica/
│  └─ música.mp3
├─ Outros/
│  └─ AutoMessenger-main/
💡 Dicas visuais (opcional)

Se quiser mostrar a interface funcionando, você pode adicionar um GIF ou print:

![Interface em ação](docs/exemplo.gif)

Coloque o GIF dentro de uma pasta docs/ no projeto.

🤝 Contribuição

Pull requests são bem-vindos!
Para sugestões ou melhorias, abra uma issue.

📝 Licença

MIT License
