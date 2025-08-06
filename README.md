# 🔍 Fr13nd5 AutoScan
Ferramenta automatizada de Pentest para Nmap e SQLMap
By K1r4_Fr13nd5 - Sociedade Fr13nd5

# ⚡ Descrição
O Fr13nd5 AutoScan é uma ferramenta interativa desenvolvida em Python para facilitar testes de segurança em redes e aplicações web.
Com ela, você pode executar scans completos com Nmap e testes de SQL Injection com SQLMap de forma rápida, organizada e com saída salva em arquivos .txt.

# ⚠ Uso exclusivo para testes éticos e ambientes autorizados. Não utilize para fins ilegais!

# ✅ Funcionalidades
✔ Banner estilizado com visual hacker.
✔ Menu interativo para escolher tipos de scans.
✔ Execução automatizada de Nmap e SQLMap.
✔ Resultados salvos em arquivos .txt automaticamente.
✔ Opção para alterar alvo sem reiniciar a ferramenta.
✔ Detecção de Ctrl + C (KeyboardInterrupt) para evitar travamentos.

# 📦 Instalação
1. Clone o repositório

git clone https://github.com/K1r4-Fr13nd5/Fr13nd5-AutoScan.git
cd Fr13nd5-AutoScan

2. Instale as dependências
   
pip install colorama
sudo apt install nmap sqlmap -y

# ▶ Como executar

python3 fr13nd5_autoscan.py

# 🛠 Menu de Opções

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

# 💾 Saídas
Todos os resultados são salvos automaticamente em arquivos .txt no mesmo diretório.

Exemplo:

nmap_scan_completo.txt
sqlmap_dbs.txt
sqlmap_tabelas_meubanco.txt
🖥 Compatibilidade
✔ Linux (Ubuntu, Debian, Kali, Parrot)
✔ Termux (Android)
✔ Windows (usando Python 3 e Nmap/SQLMap instalados)

# ⚠ Aviso Legal
Este projeto foi criado para fins educacionais e testes em ambientes autorizados.
O autor não se responsabiliza pelo uso indevido.

# 📌 Contato & Contribuição
Autor: K1r4_Fr13nd5
GitHub: https://github.com/K1r4-Fr13nd5