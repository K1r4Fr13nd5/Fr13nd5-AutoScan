#!/usr/bin/env python3
import socket
import os
import time
import platform
import subprocess
from colorama import Fore, Style, init

# Inicializa cores
init(autoreset=True)

def banner():
    os.system("clear" if os.name == "posix" else "cls")
    print(Fore.CYAN + r"""
 $$$$$$\  $$\   $$\ $$$$$$$$\  $$$$$$\         $$$$$$\                                             $$$$$$$$\  $$$$$$\  
$$  __$$\ $$ |  $$ |\__$$  __|$$  __$$\       $$  __$$\                                            $$  _____|$$  __$$\ 
$$ /  $$ |$$ |  $$ |   $$ |   $$ /  $$ |      $$ /  \__| $$$$$$$\ $$$$$$\  $$$$$$$\                $$ |      $$ /  \__|
$$$$$$$$ |$$ |  $$ |   $$ |   $$ |  $$ |      \$$$$$$\  $$  _____|\____$$\ $$  __$$\       $$$$$$\ $$$$$\    \$$$$$$\  
$$  __$$ |$$ |  $$ |   $$ |   $$ |  $$ |       \____$$\ $$ /      $$$$$$$ |$$ |  $$ |      \______|$$  __|    \____$$\ 
$$ |  $$ |$$ |  $$ |   $$ |   $$ |  $$ |      $$\   $$ |$$ |     $$  __$$ |$$ |  $$ |              $$ |      $$\   $$ |
$$ |  $$ |\$$$$$$  |   $$ |    $$$$$$  |      \$$$$$$  |\$$$$$$$\\$$$$$$$ |$$ |  $$ |              $$ |      \$$$$$$  |
\__|  \__| \______/    \__|    \______/        \______/  \_______|\_______|\__|  \__|              \__|       \______/  
""")
                                                                                                                       
    print(Fore.GREEN + "╔══════════════════════════════════════════════════════════════╗")
    print(Fore.GREEN + "║" + Fore.CYAN + "   ✦ Fr13nd5 AutoScan ✦ " + Fore.GREEN + "                                      ║")
    print(Fore.GREEN + "║" + Fore.MAGENTA + "   ★ By: K1r4_Fr13nd5   |   ☠ Sociedade Fr13nd5 ☠ " + Fore.GREEN + "            ║")
    print(Fore.GREEN + "╚══════════════════════════════════════════════════════════════╝")
    print(Fore.YELLOW + " [⚠] Uso autorizado somente para testes éticos e ambientes controlados.")
    print(Fore.CYAN + " [✓] GitHub: " + Fore.WHITE + "https://github.com/K1r4-Fr13nd5")
    print(Fore.GREEN + "══════════════════════════════════════════════════════════════\n" + Style.RESET_ALL)


def salvar_saida(comando, nome_saida):
    print(f"\n[+] Executando: {comando}")
    time.sleep(1)
    os.system(f"{comando} | tee {nome_saida}.txt")
    print(f"\n[✔] Saída salva em: {nome_saida}.txt\n")
    input("Pressione ENTER para continuar...")

def menu():
    banner()
    alvo = input("Digite o alvo (IP ou URL): ")

    while True:
        try:
            banner()
            print(f"Alvo selecionado: {alvo}")
            print("""
[1] Nmap - Scan Completo (-sS -A -p-) 
[2] Nmap - Serviços Detectados (-sV) 
[3] Nmap - Descoberta de SO (-O)
[4] Nmap - Scan UDP (-sU) 
[5] Nmap - Vulnerabilidades (--script vuln) 
[6] Nmap - Brute Force (ftp, ssh, telnet, mysql) 
[7] Nmap - Todos scripts NSE (--script=default,auth,ftp,...) 
[8] Nmap - Ping Scan (-sn) 
[9] Nmap - Scan com Aggressive Detect (-A) 
[10] Nmap - Firewall evasion (--data-length, --decoy, --spoof)
[11] SQLMap - Enumeração de Bancos (--dbs)
[12] SQLMap - Enumeração de Tabelas (--tables)
[13] SQLMap - Dump de Dados (--dump)
[14] SQLMap - Descobrir colunas (--columns) 
[15] SQLMap - Verificar usuários do banco (--users)
[16] SQLMap - Senhas encontradas (--passwords) 
[17] SQLMap - Buscar campos vulneráveis (--level --risk) 
[18] Trocar Alvo 
[0] Sair
""")
            escolha = input("Escolha a opção: ")

            # Nmap Scans
            if escolha == "1":
                salvar_saida(f"nmap -sS -A -T4 -p- {alvo}", "nmap_scan_completo")
            elif escolha == "2":
                salvar_saida(f"nmap -sV {alvo}", "nmap_servicos")
            elif escolha == "3":
                salvar_saida(f"nmap -O {alvo}", "nmap_so")
            elif escolha == "4":
                salvar_saida(f"nmap -sU -T4 {alvo}", "nmap_udp")
            elif escolha == "5":
                salvar_saida(f"nmap --script vuln {alvo}", "nmap_vulnerabilidades")
            elif escolha == "6":
                salvar_saida(f"nmap -p 21,22,23,3306 --script ftp-brute,ssh-brute,telnet-brute,mysql-brute {alvo}", "nmap_bruteforce")
            elif escolha == "7":
                salvar_saida(f"nmap -sS -p- --script=default,auth,discovery,ftp,vuln,http,smb {alvo}", "nmap_nse_completo")
            elif escolha == "8":
                salvar_saida(f"nmap -sn {alvo}", "nmap_ping_scan")
            elif escolha == "9":
                salvar_saida(f"nmap -A {alvo}", "nmap_aggressive")
            elif escolha == "10":
                salvar_saida(f"nmap -sS -T4 -f --data-length 50 --spoof 192.168.1.1 --decoy 10.0.0.1,10.0.0.2 {alvo}", "nmap_evasion")

            # SQLMap Options
            elif escolha == "11":
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" --dbs --batch --random-agent", "sqlmap_dbs")
            elif escolha == "12":
                db = input("Nome do banco: ")
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" -D {db} --tables --batch --random-agent", f"sqlmap_tabelas_{db}")
            elif escolha == "13":
                db = input("Nome do banco: ")
                tabela = input("Nome da tabela: ")
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" -D {db} -T {tabela} --dump --batch --random-agent", f"sqlmap_dump_{tabela}")
            elif escolha == "14":
                db = input("Nome do banco: ")
                tabela = input("Nome da tabela: ")
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" -D {db} -T {tabela} --columns --batch --random-agent", f"sqlmap_colunas_{tabela}")
            elif escolha == "15":
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" --users --batch --random-agent", "sqlmap_usuarios")
            elif escolha == "16":
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" --passwords --batch --random-agent", "sqlmap_senhas")
            elif escolha == "17":
                url = input("Digite a URL vulnerável: ")
                salvar_saida(f"sqlmap -u \"{url}\" --level=5 --risk=3 --batch --random-agent", "sqlmap_avancado")

            # Outras opções
            elif escolha == "18":
                alvo = input("Digite o novo alvo: ")
            elif escolha == "0":
                print("\nSaindo...")
                break
            else:
                print("Opção inválida.")
                time.sleep(1)

        except KeyboardInterrupt:
            print(Fore.RED + "\n\n[!] Execução interrompida pelo usuário. Retornando ao menu...")
            time.sleep(2)
            continue  # Volta para o menu sem encerrar tudo

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\n[!] Programa encerrado pelo usuário.")
        time.sleep(1)
        exit(0)
