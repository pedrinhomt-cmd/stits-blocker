<div align="center">
  <img src="assets/icon.png" alt="Logo do Stits Blocker" width="96" height="96" />

  # Stits Blocker

  **Guardião de foco open source para Windows — bloqueie sites, aplicativos `.exe` e celulares conectados na sua rede Wi-Fi local.**

  [![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-06B6D4.svg)](LICENSE)
  [![Plataforma: Windows](https://img.shields.io/badge/Plataforma-Windows%2010%2F11-0284C7.svg)](#requisitos)
  [![Python: 3.11+](https://img.shields.io/badge/Python-3.11%2B-8B5CF6.svg)](#executando-a-partir-do-c%C3%B3digo-fonte)

  [English](README.md) | **Português (Brasil)**
</div>

---

## Visão Geral

O **Stits Blocker** é uma aplicação desktop leve e 100% local para Windows, desenvolvida em Python e CustomTkinter. Ele ajuda a eliminar distrações reunindo quatro camadas de controle em uma única interface:

1. **Bloqueador de Sites e Redes Sociais** — Gerencia de forma segura o arquivo `C:\Windows\System32\drivers\etc\hosts`, expande subdomínios comuns (`m.`, `api.`, `web.whatsapp.com`, `youtu.be`, etc.) e executa *flush* instantâneo do cache DNS do Windows.
2. **Bloqueador de Aplicativos Desktop (`.exe`)** — Monitora processos em tempo real (`psutil`) para encerrar aplicativos bloqueados e permite criar regras de saída no **Windows Firewall**.
3. **Servidor DNS Wi-Fi Local (Celulares e Dispositivos na Rede)** — Executa um servidor DNS UDP embutido (`dnslib`) na porta `53` para que celulares, tablets e outros aparelhos do seu Wi-Fi sigam a mesma lista de bloqueio, com logs e estatísticas ao vivo.
4. **Modo Foco / Pomodoro e Bandeja do Sistema** — Temporizador de foco, temas Claro/Escuro/Windows, backup e restauração automática do `hosts` e atalhos rápidos de Bloquear/Desbloquear Tudo na bandeja do sistema (*System Tray*).

> **100% Local e Privado:** Sem contas, sem nuvem e sem telemetria. Todas as configurações e backups ficam salvos localmente em `%LOCALAPPDATA%\StitsBlocker`.

---

## Funcionalidades

- **Presets em 1 clique** para distrações populares: Instagram, Facebook, TikTok, YouTube, X (Twitter), WhatsApp Web, Reddit, Twitch, Netflix, Discord, Pinterest, sites de apostas e apps desktop (Discord, Telegram, Spotify, Steam, Roblox, Epic Games).
- **Domínios e apps personalizados** com normalização automática de URL (cole qualquer link como `https://www.instagram.com/reels/...` e ele extrai `instagram.com`).
- **Process Guard + Regras de Firewall** para encerrar executáveis ou bloquear o acesso à rede deles.
- **Servidor DNS embutido** que encaminha domínios permitidos para `1.1.1.1` / `8.8.8.8` e bloqueia os domínios listados (e subdomínios) em toda a rede local configurada.
- **Backup automático de segurança** do arquivo `hosts` original (`hosts.stits_original`) com restauração em 1 clique.
- **Modo em segundo plano (System Tray)**: ao fechar a janela, o bloqueio continua ativo discretamente ao lado do relógio.

---

## Requisitos

- **Sistema Operacional:** Windows 10 ou Windows 11 (privilégios de Administrador / UAC necessários para editar o `hosts`, gerenciar o Firewall e abrir a porta UDP 53)
- **Python:** 3.11 ou superior (necessário apenas para rodar pelo código-fonte ou compilar o `.exe`)

---

## Como Usar

### Opção 1: Baixar o Executável Pronto

Baixe a versão mais recente de `StitsBlocker.exe` na aba [Releases](https://github.com/pedrinhomt-cmd/stits-blocker/releases) e execute o arquivo. O Windows solicitará permissão de Administrador (UAC).

### Opção 2: Executar a partir do Código-Fonte

```powershell
# 1. Clone o repositório
git clone https://github.com/pedrinhomt-cmd/stits-blocker.git
cd stits-blocker

# 2. Crie e ative um ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute o Stits Blocker
python src/app.py
```

---

## Compilando o Executável (`.exe`)

O projeto inclui um script automatizado com PyInstaller:

```powershell
python build_exe.py
```

O executável será gerado em `dist/StitsBlocker.exe` já configurado com elevação UAC nativa (`--uac-admin`).

Para regerar os arquivos de ícone (`assets/icon.ico` e `assets/icon.png`):

```powershell
python create_icon.py
```

---

## Bloqueando Sites no Celular (DNS Wi-Fi)

1. Abra a aba **DNS Wi-Fi (Celulares)** no Stits Blocker e ative o **Servidor DNS Local**.
2. Anote o IP local do seu computador exibido na interface (por exemplo, `192.168.1.100`).
3. Nas configurações de Wi-Fi do celular (na mesma rede do PC), altere o DNS de Automático para **Manual / Estático** e defina o DNS Primário como o IP local do seu PC.
4. Certifique-se de que o Firewall do Windows permita tráfego UDP de entrada na porta `53` para redes **Privadas**.

> **Dica:** Utilize o servidor DNS local apenas em redes domésticas ou privadas de confiança.

---

## Estrutura do Projeto

```text
stits-blocker/
├── assets/
│   ├── icon.ico            # Ícone multi-resolução do Windows
│   └── icon.png            # Ícone em PNG
├── src/
│   ├── app.py              # Interface gráfica CustomTkinter e orquestração
│   ├── blocker_core.py     # Motor do arquivo hosts, normalização e flush DNS
│   ├── app_blocker.py      # Monitor de processos (psutil) e regras de Firewall
│   ├── dns_server.py       # Servidor DNS UDP local embutido (dnslib)
│   ├── presets.py          # Lista curada de sites e apps populares
│   ├── security.py         # Elevação UAC e backup/restauração do hosts
│   ├── storage.py          # Persistência local das configurações em JSON
│   └── tray.py             # Integração com a bandeja do sistema (pystray)
├── build_exe.py            # Script automatizado de build PyInstaller
├── create_icon.py          # Gerador programático de ícones
├── StitsBlocker.spec       # Arquivo .spec portável do PyInstaller
└── requirements.txt        # Dependências Python
```

---

## Segurança e Proteção

- O Stits Blocker altera apenas o bloco delimitado entre `# >>> STITS_BLOCKER_START >>>` e `# <<< STITS_BLOCKER_END <<<` no arquivo `hosts`, preservando quaisquer outras entradas já existentes.
- Um backup automático do `hosts` original é criado na primeira execução em `%LOCALAPPDATA%\StitsBlocker\backups\hosts.stits_original`.
- Consulte [SECURITY.md](SECURITY.md) para mais detalhes sobre privilégios e reporte responsável de vulnerabilidades.

---

## Como Contribuir

Contribuições são muito bem-vindas! Leia o guia [CONTRIBUTING.md](CONTRIBUTING.md) e o [Código de Conduta](CODE_OF_CONDUCT.md) antes de abrir um Pull Request.

---

## Licença

Este projeto é distribuído sob a **Licença MIT** — veja o arquivo [LICENSE](LICENSE) para mais detalhes.
