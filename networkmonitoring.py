import socket
import subprocess
import platform
import time
from datetime import datetime

def get_router_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    my_ip = s.getsockname()[0]
    s.close()

    router_ip = ".".join(my_ip.split(".")[:3]) + ".1"
    return router_ip
def ping(ip):
    if platform.system() == "Windows":
        cmd = ["ping", "-n", "1", ip]
    else:
        cmd = ["ping", "-c", "1", ip]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0
print ("#""="*34)
print("What language do you want to choose? / Какой язык вы хотите выбрать?")
print ("#""="*34)
i = input("1. English\n2. Russian\n")
if i == "1":
    def ask_yes_no(question):
        """A simple function to ask a yes/no question."""
        answer = input(f"{question} (y/n): ").strip().lower()
        return answer in ['y', 'yes']
    print ('-'*48)
    questions = {
        "q1": "Do you want to monitor your IP address?",
    }
    answers = {key: ask_yes_no(text) for key, text in questions.items()}

    if answers["q1"]:
        print("\nInitializing monitoring process...")
        print ('-'*48)
        ip = get_router_ip()
        print("Router IP: " + ip)
        while True:
            time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if ping(ip):
                print(f"[{time_now}] {ip} ✅ ONLINE")
            else:
                print(f"[{time_now}] {ip} ❌ OFFLINE")

            time.sleep(2)
    
    
    else:
        print("\nExiting...")
        exit()

elif i == "2":
    def ask_yes_no(question):
        """Простая функция для задавания вопроса да/нет."""
        answer = input(f"{question} (д/н): ").strip().lower()
        return answer in ['д', 'да']
    print ('-'*48)
    questions = {
        "q1": "Хотите ли вы мониторить свой IP адрес?",
    }
    answers = {key: ask_yes_no(text) for key, text in questions.items()}

    if answers["q1"]:
        print("\nИнициализация процесса мониторинга...")
        print ('-'*48)
        ip = get_router_ip()
        print("IP адрес маршрутизатора: " + ip)
        while True:
            time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if ping(ip):
                print(f"[{time_now}] {ip} ✅ ONLINE")
            else:
                print(f"[{time_now}] {ip} ❌ OFFLINE")
        
            time.sleep(2)
    else:
        print("\nВыход...")
        exit()
