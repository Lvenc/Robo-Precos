🤖 Monitor de Preços (Amazon e Mercado Livre)
Este é um script de automação e web scraping desenvolvido em Python que monitora o preço de produtos em múltiplos sites de e-commerce (Amazon e Mercado Livre).

Quando um produto atinge um preço-alvo definido pelo usuário, o script envia automaticamente uma notificação por e-mail, permitindo a compra no melhor momento.

✨ Funcionalidades
Monitoramento Multi-Site: Extrai dados de preços da Amazon e do Mercado Livre, mesmo com estruturas de HTML diferentes.

Alertas por E-mail: Envia um alerta instantâneo por e-mail (usando smtplib e Gmail) quando o preço de um item cai abaixo do valor-alvo.

Técnica Anti-Bloqueio: Utiliza o Selenium para controlar um navegador real e pausas aleatórias para simular comportamento humano, evitando ser bloqueado por CAPTCHAs.

Configuração Segura: Protege credenciais sensíveis (login e senha de e-mail) usando Variáveis de Ambiente, garantindo que nenhuma senha seja exposta no código-fonte.

🛠️ Tecnologias Utilizadas
Python 3.12

Selenium: Para automação de navegador e extração de HTML dinâmico.

BeautifulSoup4: Para fazer o parsing do HTML e encontrar os elementos de título e preço.

Webdriver-Manager: Para gerenciar automaticamente o driver do Chrome.

smtplib / ssl: Bibliotecas nativas do Python para a conexão segura e envio de e-mails.

🚀 Como Rodar o Projeto
Siga os passos abaixo para configurar e executar o monitor em sua máquina local.

1. Pré-requisitos
Python 3.9+

Google Chrome instalado

2. Clonar e Configurar o Ambiente
Bash

# 1. Clone este repositório
git clone https://github.com/SEU-USUARIO/NOME-DO-PROJETO.git
cd NOME-DO-PROJETO

# 2. Crie um ambiente virtual (venv)
python -m venv .venv

# 3. Ative o ambiente virtual
# No Windows (CMD/PowerShell):
.\.venv\Scripts\activate
# No macOS/Linux:
source .venv/bin/activate

# 4. Instale as dependências
pip install -r requirements.txt
3. Configurar Variáveis de Ambiente (E-mail de Alerta)
Este projeto nunca armazena suas senhas no código. Usamos variáveis de ambiente para segurança.

A. Gere uma "Senha de App" no Google: Para o envio de e-mails funcionar, o Gmail exige uma senha específica para aplicativos.

Acesse sua Conta Google > Segurança.

Ative a "Verificação em duas etapas" (obrigatório).

Na mesma página de Segurança, vá em "Senhas de app".

Gere uma nova senha para um app "Outro (nome personalizado)" e copie a senha de 16 letras fornecida.

B. Configure as Variáveis: Você precisa informar ao script qual e-mail usar e a senha que acabou de gerar. Se estiver usando o PyCharm, a forma mais fácil é:

Vá em Edit Configurations... (ao lado do botão "Play").

Encontre o campo "Environment variables" e clique no ícone ... ou 📁 para abrir o editor.

Adicione as 3 variáveis a seguir:

EMAIL_USUARIO: O seu e-mail do Gmail que vai enviar os alertas.

EMAIL_SENHA: A senha de app de 16 letras que você gerou.

EMAIL_DESTINO: O e-mail que vai receber os alertas (pode ser o seu pessoal).

4. Configurar o Script
Abra o arquivo monitor_final.py (ou como você o chamou) e personalize a lista produtos_para_monitorar:

Python

# Adicione ou edite as URLs e preços-alvo
produtos_para_monitorar = [
    { 
        'url': 'https://www.amazon.com.br/LINK-DO-SEU-PRODUTO-AQUI', 
        'preco_alvo': 500.00 
    },
    { 
        'url': 'https://www.mercadolivre.com.br/LINK-DO-SEU-PRODUTO-AQUI', 
        'preco_alvo': 1200.00 
    },
]
5. Executar!
Com o ambiente ativado e as variáveis configuradas, basta rodar o script:

Bash

python monitor_final.py
O navegador Chrome abrirá e começará a verificação. Se algum preço estiver abaixo do alvo, você receberá um e-mail.

⏰ Como Automatizar (Opcional)
Um script de monitoramento precisa rodar sozinho. Você pode fazer isso de duas formas:

Local (Windows): Agendador de Tarefas

Você pode usar o "Agendador de Tarefas" nativo do Windows para executar o script (python.exe monitor_final.py) em um horário específico (ex: todo dia às 9h).

Desvantagem: Seu computador precisa estar ligado e online no horário agendado.

Nuvem (Grátis): PythonAnywhere

Você pode criar uma conta gratuita no PythonAnywhere.

Faça o upload do seu código e instale as bibliotecas lá.

Configure as Variáveis de Ambiente no painel do PythonAnywhere.

Crie uma "Scheduled Task" (Tarefa Agendada) para rodar seu script automaticamente todos os dias.