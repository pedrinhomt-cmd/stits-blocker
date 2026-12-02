<div align="center">

  <a href="https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest">
    <img src="assets/banner.png" alt="Stits Blocker — Guardião de Foco Open Source para Windows e DNS Wi-Fi Local" width="100%" />
  </a>

  <br />
  <br />

  [![CI Build](https://img.shields.io/github/actions/workflow/status/pedrinhomt-cmd/stits-blocker/ci.yml?style=for-the-badge&logo=githubactions&logoColor=white&label=CI%20Build)](https://github.com/pedrinhomt-cmd/stits-blocker/actions/workflows/ci.yml)
  [![Última Release](https://img.shields.io/github/v/release/pedrinhomt-cmd/stits-blocker?style=for-the-badge&color=06B6D4&logo=github&logoColor=white&label=Release)](https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest)
  [![Downloads](https://img.shields.io/github/downloads/pedrinhomt-cmd/stits-blocker/total?style=for-the-badge&color=8B5CF6&logo=windows&logoColor=white)](https://github.com/pedrinhomt-cmd/stits-blocker/releases)
  [![Licença: MIT](https://img.shields.io/github/license/pedrinhomt-cmd/stits-blocker?style=for-the-badge&color=10B981&label=Licen%C3%A7a)](LICENSE)
  [![Stars](https://img.shields.io/github/stars/pedrinhomt-cmd/stits-blocker?style=for-the-badge&color=F59E0B)](https://github.com/pedrinhomt-cmd/stits-blocker/stargazers)

  <br />

  [![Baixar para Windows](https://img.shields.io/badge/Baixar_StitsBlocker.exe-Windows_10%2F11-0284C7?style=for-the-badge&logo=windows11&logoColor=white)](https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest/download/StitsBlocker.exe)
  [![Site Oficial & Simulador](https://img.shields.io/badge/Site_%26_Simulador_Ao_Vivo-GitHub_Pages-0F172A?style=for-the-badge&logo=githubpages&logoColor=22D3EE)](https://pedrinhomt-cmd.github.io/stits-blocker/)

  <p>
    <a href="README.md">English</a> &nbsp;•&nbsp;
    <strong>Português (Brasil)</strong>
  </p>

  <p>
    <a href="#-por-que-usar-o-stits-blocker">Por que usar?</a> &nbsp;·&nbsp;
    <a href="#-preview-da-interface">Preview</a> &nbsp;·&nbsp;
    <a href="#-como-funciona">Arquitetura</a> &nbsp;·&nbsp;
    <a href="#-como-usar">Como Usar</a> &nbsp;·&nbsp;
    <a href="#-bloqueando-celulares-no-wi-fi">DNS Wi-Fi (Celulares)</a> &nbsp;·&nbsp;
    <a href="#-roadmap">Roadmap</a>
  </p>

</div>

---

## ✨ O que é o Stits Blocker?

O **Stits Blocker** é um guardião de foco rápido, **100% local e open source** para Windows. Em vez de depender de extensões de navegador fáceis de burlar em aba anônima ou em outro browser, ele atua diretamente no **sistema operacional e na rede local** — bloqueando sites, aplicativos desktop `.exe` e até celulares conectados ao seu Wi-Fi em uma única interface.

> [!IMPORTANT]
> **Sem nuvem. Sem conta. Sem telemetria.** Todas as regras, logs e backups ficam exclusivamente no seu PC (`%LOCALAPPDATA%\StitsBlocker`).

---

## 🖥️ Preview da Interface

<div align="center">
  <img src="assets/preview.png" alt="Preview da Interface Desktop do Stits Blocker" width="96%" />
</div>

---

## ⚡ Por que usar o Stits Blocker?

| Recurso | **Stits Blocker** | Extensões de Navegador | Editar `hosts` na mão |
| :--- | :---: | :---: | :---: |
| Funciona em **todos os navegadores** e aba anônima | ✅ | ❌ | ✅ |
| Expande subdomínios automaticamente (`m.`, `api.`, `youtu.be`) | ✅ | ⚠️ Parcial | ❌ Manual |
| *Flush* instantâneo do cache DNS do Windows | ✅ | ❌ | ❌ Manual |
| Bloqueia **apps desktop `.exe`** (Process Guard + Firewall) | ✅ | ❌ | ❌ |
| Bloqueia **celulares e tablets no Wi-Fi** (DNS embutido `:53`) | ✅ | ❌ | ❌ |
| Presets em 1 clique e **Modo Foco / Pomodoro** | ✅ | ⚠️ Parcial | ❌ |
| Backup automático do `hosts` e restauração em 1 clique | ✅ | N/A | ❌ |
| 100% local, open source e gratuito (MIT) | ✅ | ⚠️ Varia | ✅ |

---

## 🛡️ Recursos Principais

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🌐 Bloqueador de Sites & Redes Sociais</h3>
      <p>Gerencia regras isoladas em <code>C:\Windows\System32\drivers\etc\hosts</code>, normaliza URLs coladas automaticamente, expande subdomínios comuns e executa <em>flush</em> DNS instantâneo.</p>
    </td>
    <td width="50%" valign="top">
      <h3>💻 Bloqueador de Apps Desktop (.exe)</h3>
      <p>Monitora processos em tempo real com <code>psutil</code> para encerrar apps bloqueados automaticamente e cria regras de bloqueio de saída no <strong>Windows Firewall</strong>.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>📡 Servidor DNS Wi-Fi Embutido</h3>
      <p>Executa um servidor DNS UDP local (<code>dnslib</code>) na porta <code>53</code> para que celulares e dispositivos do seu Wi-Fi sigam sua lista de bloqueio, encaminhando o tráfego liberado para <code>1.1.1.1</code> / <code>8.8.8.8</code>.</p>
    </td>
    <td width="50%" valign="top">
      <h3>⏱️ Modo Foco, Temas & Bandeja do Sistema</h3>
      <p>Inclui temporizador Foco/Pomodoro, temas Claro/Escuro/Windows, logs em tempo real, backup automático do <code>hosts</code> e atalhos rápidos de Bloquear/Desbloquear Tudo na bandeja.</p>
    </td>
  </tr>
</table>

---

## 🧩 Presets Prontos em 1 Clique

| Categoria | Presets Inclusos |
| :--- | :--- |
| **Redes Sociais** | Instagram, Facebook & Messenger, TikTok, X (Twitter), Reddit, Pinterest |
| **Vídeo & Streaming** | YouTube (+ `m.youtube.com`, `youtu.be`, `music.youtube.com`), Twitch, Netflix |
| **Mensageiros** | WhatsApp Web, Discord Web |
| **Apostas & Jogos** | Presets de apostas (`bet365.com` e domínios personalizados ilimitados) |
| **Apps Desktop (`.exe`)** | Discord, Telegram, Spotify, Steam, Roblox Player, Epic Games Launcher |

---

## 🏗️ Como Funciona

```mermaid
flowchart LR
    UI["Stits Blocker GUI<br/>(CustomTkinter + Tray)"] --> HOSTS["Motor Hosts<br/>(0.0.0.0 + DNS Flush)"]
    UI --> GUARD["Bloqueador de Apps<br/>(Process Guard + Firewall)"]
    UI --> DNS["Servidor DNS Local<br/>(UDP :53 via dnslib)"]

    HOSTS --> PC["PC Windows<br/>(Todos os Navegadores)"]
    GUARD --> APPS["Apps Desktop<br/>(.exe Bloqueados)"]
    PHONE["Celulares & Tablets<br/>(Mesmo Wi-Fi)"] --> DNS
    DNS -- "Domínio Bloqueado" --> DROP["0.0.0.0 / Bloqueado"]
    DNS -- "Domínio Permitido" --> UP["DNS Upstream<br/>(1.1.1.1 / 8.8.8.8)"]
```

---

## 🚀 Como Usar

### Opção 1 — Baixar o Executável Pronto (Recomendado)

1. Baixe o **`StitsBlocker.exe`** na [Última Release](https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest).
2. *(Opcional)* Confira a integridade comparando com o arquivo `StitsBlocker.exe.sha256` publicado na release:
   ```powershell
   Get-FileHash .\StitsBlocker.exe -Algorithm SHA256
   ```
3. Execute o `StitsBlocker.exe` e aceite a solicitação de Administrador (UAC) do Windows.

### Opção 2 — Executar pelo Código-Fonte (Python 3.11+)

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

### Opção 3 — Compilar seu Próprio `.exe`

```powershell
python build_exe.py
```

O executável será gerado em `dist/StitsBlocker.exe` com elevação UAC nativa do Windows (`--uac-admin`).

---

## 📱 Bloqueando Celulares no Wi-Fi

1. Abra a aba **DNS Wi-Fi (Celulares)** no Stits Blocker e ative o **Servidor DNS Local**.
2. Anote o IP local do seu PC exibido na interface (por exemplo, `192.168.1.100`).
3. Nas configurações de Wi-Fi do celular (na mesma rede do PC), altere o DNS para **Manual / Estático** e defina o DNS Primário como o IP local do seu computador.
4. Permita o tráfego de entrada **UDP porta `53`** no Firewall do Windows para redes **Privadas**.

> [!TIP]
> Ative o servidor DNS local apenas em redes domésticas ou privadas de confiança.

---

## 📂 Estrutura do Projeto

```text
stits-blocker/
├── .github/
│   ├── ISSUE_TEMPLATE/     # Formulários de Bug Report e Feature Request
│   └── workflows/          # CI automatizado e build de Release (.exe) no GitHub Actions
├── assets/
│   ├── banner.png          # Banner hero e Social Preview do GitHub (1280x640)
│   ├── preview.png         # Showcase da interface desktop
│   ├── icon.ico            # Ícone multi-resolução do Windows
│   └── icon.png            # Ícone PNG
├── src/
│   ├── app.py              # Interface CustomTkinter e controlador principal
│   ├── blocker_core.py     # Motor do arquivo hosts, normalização e flush DNS
│   ├── app_blocker.py      # Monitor de processos (psutil) e regras de Firewall
│   ├── dns_server.py       # Servidor DNS UDP local embutido (dnslib)
│   ├── presets.py          # Presets curados de sites e apps populares
│   ├── security.py         # Elevação UAC e backup/restauração do hosts
│   ├── storage.py          # Persistência local das configurações em JSON
│   └── tray.py             # Ícone e menu na bandeja do sistema (pystray)
├── build_exe.py            # Script automatizado de build PyInstaller
├── create_icon.py          # Gerador programático de ícones
├── StitsBlocker.spec       # Arquivo .spec portável do PyInstaller
└── requirements.txt        # Dependências Python
```

---

## 🗺️ Roadmap

- [x] Bloqueador atômico via `hosts` com expansão de subdomínios e *flush* DNS
- [x] Bloqueador de apps `.exe` (Process Guard + Windows Firewall)
- [x] Servidor DNS Wi-Fi local embutido para celulares e dispositivos na rede
- [x] CI e Releases automatizadas no GitHub Actions com `StitsBlocker.exe` e SHA-256
- [ ] Agendamento por horários (ex.: horário de trabalho ou estudo)
- [ ] Modo Foco Estrito (bloquear desativação até o fim do timer)
- [ ] Seletor de idioma na interface (Português / Inglês)
- [ ] Importação e exportação de listas de bloqueio (`.txt` / `.json`)

Tem alguma ideia? [Abra uma Feature Request](https://github.com/pedrinhomt-cmd/stits-blocker/issues/new?template=feature_request.yml)!

---

## 🔒 Segurança e Proteção

- O Stits Blocker altera apenas o bloco delimitado entre `# >>> STITS_BLOCKER_START >>>` e `# <<< STITS_BLOCKER_END <<<`, preservando todas as demais entradas do seu arquivo `hosts`.
- Um backup automático do `hosts` original é criado na primeira execução em `%LOCALAPPDATA%\StitsBlocker\backups\hosts.stits_original` com restauração em 1 clique.
- Consulte [SECURITY.md](SECURITY.md) para detalhes sobre privilégios e reporte responsável de vulnerabilidades.

---

## 🤝 Contribuição e Licença

Contribuições, relatos de bugs, novos presets e Pull Requests são sempre bem-vindos! Leia [CONTRIBUTING.md](CONTRIBUTING.md) e nosso [Código de Conduta](CODE_OF_CONDUCT.md) para começar.

Distribuído sob a **[Licença MIT](LICENSE)**.

<div align="center">
  <br />
  <strong>Se o Stits Blocker te ajudar a manter o foco, considere deixar uma ⭐ no repositório!</strong>
</div>
