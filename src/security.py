"""
Stits Blocker - Security & Privilege Management
Gerencia detecção e elevação de Administrador (UAC) e backup do arquivo hosts.
"""
import os
import sys
import ctypes
import shutil
from datetime import datetime

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
BACKUP_DIR = os.path.join(os.environ.get("LOCALAPPDATA", "C:"), "StitsBlocker", "backups")


def is_admin() -> bool:
    """Verifica se o processo atual possui privilégios de Administrador no Windows."""
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def request_admin_elevation():
    """
    Se o aplicativo não estiver em modo Administrador, reinicia solicitando elevação UAC.
    """
    if is_admin():
        return True

    # Obter o executável ou script atual
    if getattr(sys, 'frozen', False):
        # Executando como .exe compilado
        executable = sys.executable
        params = " ".join([f'"{arg}"' for arg in sys.argv[1:]])
    else:
        # Executando como script python
        executable = sys.executable
        script = sys.argv[0]
        params = f'"{script}" ' + " ".join([f'"{arg}"' for arg in sys.argv[1:]])

    # Executa com verbo 'runas' (solicita UAC)
    ret = ctypes.windll.shell32.ShellExecuteW(
        None,
        "runas",
        executable,
        params,
        None,
        1  # SW_SHOWNORMAL
    )

    # Código de retorno > 32 indica sucesso na solicitação
    if ret > 32:
        sys.exit(0)
    else:
        return False


def ensure_hosts_backup():
    """
    Cria um backup inicial do arquivo hosts original (hosts.stits_original)
    e um backup com timestamp antes de qualquer alteração.
    """
    try:
        os.makedirs(BACKUP_DIR, exist_ok=True)

        if not os.path.exists(HOSTS_PATH):
            return False

        original_backup = os.path.join(BACKUP_DIR, "hosts.stits_original")
        if not os.path.exists(original_backup):
            shutil.copy2(HOSTS_PATH, original_backup)

        # Backup rotativo timestamped
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ts_backup = os.path.join(BACKUP_DIR, f"hosts_backup_{timestamp}.bak")
        shutil.copy2(HOSTS_PATH, ts_backup)
        return True
    except Exception as e:
        print(f"[Security] Erro ao criar backup do hosts: {e}")
        return False


def restore_original_hosts() -> bool:
    """
    Restaura o arquivo hosts para o estado original antes da instalação do Stits Blocker.
    """
    try:
        original_backup = os.path.join(BACKUP_DIR, "hosts.stits_original")
        if os.path.exists(original_backup):
            shutil.copy2(original_backup, HOSTS_PATH)
            return True
        else:
            # Se não houver backup original, limpa as tags do Stits Blocker
            if os.path.exists(HOSTS_PATH):
                with open(HOSTS_PATH, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()

                tag_start = "# >>> STITS_BLOCKER_START >>>"
                tag_end = "# <<< STITS_BLOCKER_END <<<"

                if tag_start in content and tag_end in content:
                    before = content.split(tag_start)[0]
                    after = content.split(tag_end)[1]
                    clean_content = (before + after).strip() + "\n"
                    with open(HOSTS_PATH, 'w', encoding='utf-8') as f:
                        f.write(clean_content)
                return True
    except Exception as e:
        print(f"[Security] Erro ao restaurar hosts original: {e}")
        return False
    return False
