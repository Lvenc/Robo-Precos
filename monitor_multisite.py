import time
import re
import random
import smtplib  # Para enviar e-mail
import ssl  # Para conexão segura
import os  # Para ler as variáveis de ambiente
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# --- 1. NOSSOS ALVOS ---
produtos_para_monitorar = [
    #  Aqui é a lista para você colocar os produtos que tem interesse
    {
        'url': 'https://www.amazon.com.br/Logitech-SUPERLIGHT-Assim%C3%A9trico-Program%C3%A1veis-Recarreg%C3%A1vel/dp/B0DNRQMTGH/',
        'preco_alvo': 600.00
    },
    {
        'url': 'https://www.amazon.com.br/Monitor-Gamer-AOC-Ajust%C3%A1vel-C27GZ/dp/B0FGDJQ68P/',
        'preco_alvo': 1000.00
    },
    {
        'url': 'https://www.amazon.com.br/Fritadeira-AirFryer-HQ-Mec%C3%A2nica-HQ-AFO12LMVG/dp/B0FHWSY7VT/',
        'preco_alvo': 250.00
    },
    {
        'url': 'https://www.mercadolivre.com.br/monitor-lg-ultragear-27gn750-27-ips-full-hd-240hz-1ms-gtg-nvidia-g-sync-hdmi-usb-30-e-ajustes-de-inclinaco-preto/p/MLB46168540',
        'preco_alvo': 1500.00
    },
    {
        'url': 'https://www.mercadolivre.com.br/fritadeira-eletrica-airfryer-philips-walita-essential-xl-ri9270-painel-digital-potncia-2000w-62-litros-preta/p/MLB24167760',
        'preco_alvo': 700.00
    },
]


# --- FUNÇÃO DE ALERTA POR E-MAIL  ---

def enviar_alerta_email(titulo, preco_atual, url):
    # Lê as variáveis de ambiente que configuramos no PyCharm
    remetente = os.getenv('EMAIL_USUARIO')
    senha = os.getenv('EMAIL_SENHA')
    destinatario = os.getenv('EMAIL_DESTINO')

    if not remetente or not senha or not destinatario:
        print("!!! ERRO: Variáveis de ambiente (EMAIL_USUARIO, EMAIL_SENHA, EMAIL_DESTINO) não configuradas.")
        print("!!! O alerta NÃO será enviado por e-mail.")
        return

    # --- Configurações do E-mail (Fiz para Gmail) ---
    host_smtp = "smtp.gmail.com"
    porta = 465  # Para SSL

    # Cria o corpo do e-mail
    assunto = f"ALERTA DE PREÇO: {titulo}"
    corpo = f"""
    O produto que você está monitorando atingiu o preço alvo!

    Produto: {titulo}
    Preço Atual: R$ {preco_atual:.2f}

    CORRA E COMPRE AGORA:
    {url}
    """

    # Monta a mensagem final (precisa ser formatado assim)
    mensagem = f"Subject: {assunto}\nFrom: {remetente}\nTo: {destinatario}\n\n{corpo}"

    # Conexão segura
    contexto_ssl = ssl.create_default_context()

    print(f"Enviando alerta por e-mail para {destinatario}...")
    try:
        with smtplib.SMTP_SSL(host_smtp, porta, context=contexto_ssl) as servidor:
            servidor.login(remetente, senha)
            # sendmail não lida bem com acentos, por isso usamos .encode('utf-8')
            servidor.sendmail(remetente, destinatario, mensagem.encode('utf-8'))
        print("E-mail de alerta enviado com sucesso!")
    except Exception as e:
        print(f"!!! FALHA AO ENVIAR E-MAIL: {e}")


# --- RESTANTE DO CÓDIGO  ---

def configurar_driver():

    options = webdriver.ChromeOptions()
    options.add_argument(
        'user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    options.add_argument("--disable-extensions")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    servico = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=servico, options=options)
    driver.implicitly_wait(3)
    return driver


def extrair_preco(texto_preco):

    preco_limpo = re.sub(r'[^\d,]', '', texto_preco)
    preco_limpo = preco_limpo.replace(',', '.')
    if preco_limpo.count('.') > 1:
        partes = preco_limpo.split('.')
        preco_limpo = f"{''.join(partes[:-1])}.{partes[-1]}"
    try:
        return float(preco_limpo)
    except (ValueError, TypeError):
        print(f"Erro ao converter preço: '{texto_preco}' virou '{preco_limpo}'")
        return None


def checar_e_alertar(titulo, preco_atual, preco_alvo, url):
    """Função central de verificação e alerta"""
    if preco_atual is None:
        print(f"Não foi possível converter o preço para '{titulo}'.\n")
        return

    print(f"Produto: {titulo}")
    print(f"Preço Atual: R$ {preco_atual:.2f}")
    print(f"Preço Alvo: R$ {preco_alvo:.2f}")

    if preco_atual <= preco_alvo:
        print("=" * 30)
        print(f"🎉 ALERTA DE PREÇO! 🎉")
        print(f"O produto '{titulo}' atingiu o preço alvo!")
        print(f"Preço atual: R$ {preco_atual:.2f}")
        print(f"Link: {url}")

        enviar_alerta_email(titulo, preco_atual, url)

        print("=" * 30)
    print("-" * 20)


#  (Funções processar_amazon e processar_mercadolivre)
def processar_amazon(driver, url, preco_alvo):
    try:
        driver.get(url)
        tempo_de_espera_maximo = 20
        WebDriverWait(driver, tempo_de_espera_maximo).until(
            EC.presence_of_element_located((By.ID, "productTitle"))
        )
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        titulo_elemento = soup.find(id='productTitle')
        titulo = titulo_elemento.get_text().strip() if titulo_elemento else "Título não encontrado"
        preco_elemento = soup.find(class_='a-offscreen')
        if not preco_elemento:
            print(f"Título '{titulo}' (Amazon) encontrado, mas preço não. Pode estar indisponível.\n")
            return
        preco_atual = extrair_preco(preco_elemento.get_text())
        checar_e_alertar(titulo, preco_atual, preco_alvo, url)
    except TimeoutException:
        print(f"Erro na Amazon: Timeout de {tempo_de_espera_maximo}s. Pode ser CAPTCHA.")
        print("-" * 20)
    except Exception as e:
        print(f"Erro inesperado ao processar Amazon: {e}")


def processar_mercadolivre(driver, url, preco_alvo):
    try:
        driver.get(url)
        tempo_de_espera_maximo = 20
        WebDriverWait(driver, tempo_de_espera_maximo).until(
            EC.presence_of_element_located((By.CLASS_NAME, "ui-pdp-price__main-container"))
        )
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        titulo_elemento = soup.find('h1', class_='ui-pdp-title')
        titulo = titulo_elemento.get_text().strip() if titulo_elemento else "Título não encontrado"
        preco_inteiros_el = soup.find(class_='andes-money-amount__fraction')
        preco_centavos_el = soup.find(class_='andes-money-amount__cents')
        if not preco_inteiros_el:
            print(f"Título '{titulo}' (ML) encontrado, mas preço não. Pode estar indisponível.\n")
            return
        texto_inteiros = preco_inteiros_el.get_text()
        texto_centavos = preco_centavos_el.get_text() if preco_centavos_el else "00"
        texto_preco_completo = f"{texto_inteiros},{texto_centavos}"
        preco_atual = extrair_preco(texto_preco_completo)
        checar_e_alertar(titulo, preco_atual, preco_alvo, url)
    except TimeoutException:
        print(f"Erro no ML: Timeout de {tempo_de_espera_maximo}s. Pode ser CAPTCHA.")
        print("-" * 20)
    except Exception as e:
        print(f"Erro inesperado ao processar Mercado Livre: {e}")


#    (Função verificar_precos)
def verificar_precos():
    driver = configurar_driver()
    print("Driver do Selenium configurado. Iniciando verificação...\n")
    for produto in produtos_para_monitorar:
        url = produto['url']
        preco_alvo = produto['preco_alvo']
        url_limpa = url.split('?')[0]
        print(f"Verificando: {url_limpa[:70]}...")
        if 'amazon.com.br' in url:
            processar_amazon(driver, url, preco_alvo)
        elif 'mercadolivre.com.br' in url:
            processar_mercadolivre(driver, url, preco_alvo)
        else:
            print(f"Site não suportado: {url}")
            print("-" * 20)
        pausa = random.randint(7, 15)
        print(f"...pausando por {pausa} segundos para parecer humano...")
        time.sleep(pausa)
    driver.quit()
    print("Verificação concluída. Navegador fechado.")


# --- Roda a função principal ---
if __name__ == "__main__":
    verificar_precos()