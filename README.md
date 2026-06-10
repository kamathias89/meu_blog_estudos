# 🚀 Meu Diário de Estudos Dev

Pensei em criar um blog para: 
1- Ir documentando meus estudos diários e assim fixar bem o conteúdo;
2- Praticar os conceitos e tecnologias que já estudei e/ou estou estudando;
3- Inspirar novas pessoas a estudarem programação também. 


## 🔗 Links Úteis
* **Site em Produção:** [Acesse o Blog Online](https://kmathiasdev.pythonanywhere.com)

## 🛠️ Tecnologias Utilizadas
* **Back-end:** Python e Django
* **Front-end:** HTML5 semântico, CSS3 
* **Deploy/Hospedagem:** PythonAnywhere
* **Versionamento:** Git e GitHub

## 🧠 Aprendizados e Desafios Superados neste Projeto
* **Estrutura Django:** Criação de apps, rotas (`urls.py`), views e integração com templates dinâmicos.
* **Arquivos de Mídia e Estáticos:** Configuração de diretórios de produção e uso do comando `collectstatic` para renderização correta de avatares e imagens no servidor.
* **Banco de Dados:** Manipulação do painel administrativo do Django para criação e publicação de posts com imagens anexadas.
* **Deploy Real:** Resolução de caminhos de ambiente (local vs. produção) e gerenciamento de permissões de segurança.

## 💻 Como rodar o projeto localmente

1. Clone o repositório:
`git clone https://github.com/kamathias89/meu_blog_estudos.git`

2. Crie e ative a sua máquina virtual (venv).

3. Instale as dependências:
`pip install -r requirements.txt`

4. Rode as migrações e inicie o servidor:
`python manage.py migrate`
`python manage.py runserver`