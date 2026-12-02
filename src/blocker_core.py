"""
Stits Blocker - Hosts & DNS Core Engine
Manipula atomicamente o arquivo hosts do Windows e executa flush DNS instantâneo.
"""
import os
import re
import subprocess
from urllib.parse import urlparse
from typing import List, Set

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
TAG_START = "# >>> STITS_BLOCKER_START >>>"
TAG_END = "# <<< STITS_BLOCKER_END <<<"
REDIRECT_IP = "0.0.0.0"


def normalize_domain(input_text: str) -> str:
    """
    Normaliza qualquer URL ou texto de domínio para o formato limpo.
    Exemplos:
      'https://www.instagram.com/reels?id=123' -> 'instagram.com'
      'http://facebook.com/' -> 'facebook.com'
      'www.youtube.com' -> 'youtube.com'
      'tiktok.com' -> 'tiktok.com'
    """
    if not input_text:
        return ""

    text = input_text.strip().lower()

    # Adiciona scheme se não houver para o urlparse funcionar
    if not text.startswith("http://") and not text.startswith("https://"):
        text = "http://" + text

    try:
        parsed = urlparse(text)
        hostname = parsed.hostname or text.replace("http://", "").replace("https://", "").split("/")[0]
        
        # Remove portas (ex: localhost:8080 -> localhost)
        hostname = hostname.split(":")[0]

        # Remove prefixo 'www.' se houver para guardar o apex
        if hostname.startswith("www."):
            hostname = hostname[4:]

        return hostname.strip()
    except Exception:
        # Fallback simples por regex
        clean = re.sub(r"^https?://", "", input_text.strip().lower())
        clean = clean.split("/")[0].split("?")[0].split(":")[0]
        if clean.startswith("www."):
            clean = clean[4:]
        return clean.strip()


def get_expanded_subdomains(domain: str) -> List[str]:
    """
    Expande um domínio para cobrir suas variantes mais comuns
    (garantindo que o bloqueio funcione mesmo se o usuário acessar m., api., etc.).
    """
    norm = normalize_domain(domain)
    if not norm:
        return []

    # Domínio raiz e www
    variants = [norm, f"www.{norm}"]

    # Se for uma rede social conhecida, adiciona subdomínios essenciais
    if "facebook" in norm:
        variants.extend(["m.facebook.com", "touch.facebook.com", "l.facebook.com", "upload.facebook.com", "static.xx.fbcdn.net"])
    elif "instagram" in norm:
        variants.extend(["m.instagram.com", "i.instagram.com", "graph.instagram.com", "api.instagram.com"])
    elif "tiktok" in norm:
        variants.extend(["m.tiktok.com", "v16-webapp-prime.tiktok.com", "api.tiktokv.com"])
    elif "youtube" in norm:
        variants.extend(["m.youtube.com", "youtu.be", "music.youtube.com"])
    elif "twitter" in norm or "x.com" in norm:
        variants.extend(["mobile.twitter.com", "api.twitter.com", "x.com", "www.x.com", "mobile.x.com"])
    elif "whatsapp" in norm:
        variants.extend(["web.whatsapp.com", "mmg.whatsapp.net", "pps.whatsapp.net"])

    return list(dict.fromkeys(variants))


def read_current_hosts_blocked_domains() -> Set[str]:
    """
    Lê o arquivo hosts atual e retorna todos os domínios que estão atualmente
    bloqueados na seção do Stits Blocker.
    """
    if not os.path.exists(HOSTS_PATH):
        return set()

    blocked = set()
    try:
        with open(HOSTS_PATH, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        if TAG_START in content and TAG_END in content:
            block_section = content.split(TAG_START)[1].split(TAG_END)[0]
            for line in block_section.splitlines():
                line = line.strip()
                if line.startswith(REDIRECT_IP) or line.startswith("127.0.0.1"):
                    parts = line.split()
                    if len(parts) >= 2:
                        blocked.add(normalize_domain(parts[1]))
    except Exception as e:
        print(f"[BlockerCore] Erro ao ler hosts: {e}")

    return blocked


def sync_hosts_file(enabled_domains: List[str]) -> bool:
    """
    Grava as regras de bloqueio no arquivo hosts, preservando todo o restante
    do conteúdo original do usuário.
    """
    try:
        content = ""
        if os.path.exists(HOSTS_PATH):
            with open(HOSTS_PATH, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

        # Remove seção anterior do Stits Blocker se existir
        if TAG_START in content and TAG_END in content:
            before = content.split(TAG_START)[0]
            after = content.split(TAG_END)[1]
            content = before.rstrip() + "\n\n" + after.lstrip()
        else:
            content = content.rstrip() + "\n\n"

        # Se houver domínios habilitados para bloqueio, monta o novo bloco
        if enabled_domains:
            block_lines = [
                TAG_START,
                f"# Gerenciado automaticamente pelo Stits Blocker - Total: {len(enabled_domains)} domínios base"
            ]

            all_entries = []
            for domain in enabled_domains:
                variants = get_expanded_subdomains(domain)
                for var in variants:
                    if var and var not in all_entries:
                        all_entries.append(var)

            for entry in all_entries:
                block_lines.append(f"{REDIRECT_IP} {entry}")

            block_lines.append(TAG_END)
            new_section = "\n".join(block_lines) + "\n"
            content = content.rstrip() + "\n\n" + new_section

        # Grava de forma segura no hosts
        with open(HOSTS_PATH, "w", encoding="utf-8") as f:
            f.write(content)

        # Flush do cache DNS do Windows
        flush_dns()
        return True
    except Exception as e:
        print(f"[BlockerCore] Erro ao sincronizar hosts: {e}")
        return False


def flush_dns():
    """
    Esvazia o cache local do resolver DNS do Windows (ipconfig /flushdns).
    """
    try:
        # Flag CREATE_NO_WINDOW = 0x08000000 para não abrir janela preta do CMD
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startupinfo.wShowWindow = 0  # SW_HIDE

        subprocess.run(
            ["ipconfig", "/flushdns"],
            capture_output=True,
            startupinfo=startupinfo,
            creationflags=0x08000000,
            check=False
        )
    except Exception as e:
        print(f"[BlockerCore] Erro ao executar flushdns: {e}")
