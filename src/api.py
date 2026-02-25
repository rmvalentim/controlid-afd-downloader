import requests
import datetime
import os

def run(clock_number, ip, user, password, pasta, status_callback=None):

    clock_number = clock_number
    IP = ip
    USER = user
    PASSWORD = password
    pasta = pasta
    
    if status_callback:
        status_callback("Autenticando...")
    
    session = login(IP, USER, PASSWORD)
    
    if status_callback:
        status_callback("Baixando arquivo AFD...")
    
    content = donwload_afd(IP, session)

    # Número do relógio com 2 dígitos
    formated_number = str(clock_number).zfill(2)

    # Data no formato ddMMyyyy
    data_download = datetime.datetime.now().strftime("%d%m%Y")

    # Nome final do arquivo
    filename = f"AFD_{formated_number}_{data_download}.txt"

    fullpath = os.path.join(pasta, filename)

    if status_callback:
        status_callback("Salvando arquivo...")
    
    with open(fullpath, "wb") as f:
        f.write(content)

def login(ip, user, password):
    if not ip or not user or not password:
        raise ValueError("IP, user, and password must be provided")
    url = f"https://{ip}/login.fcgi"

    payload = {
        "login": user,
        "password": password
    }

    headers = {"Content-Type": "application/json"}
    result = requests.post(url, json=payload, headers=headers, verify=False)
    if result.status_code == 200:
        session = result.json().get("session")
        return session
    else:        
        raise Exception(f"Login failed with status code {result.status_code}: {result.text}")
    
def donwload_afd(ip, session):
    url = f"https://{ip}/get_afd.fcgi?session={session}&mode=671"
    headers = {"Content-Type": "application/json"}
    result = requests.post(url, headers=headers, verify=False)
    if result.status_code == 200:
        return result.content
    else:
        raise Exception(f"Download failed with status code {result.status_code}: {result.text}")