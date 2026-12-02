"""
Stits Blocker - Windows Application & Process Blocker
Monitora processos em tempo real (Process Guard) e gerencia regras no Windows Firewall.
"""
import os
import time
import threading
import subprocess
from typing import List, Dict, Callable
import psutil


class AppBlockerWatcher:
    """
    Watcher que roda em uma thread em segundo plano, monitorando e encerrando
    processos de aplicativos bloqueados.
    """
    def __init__(self, on_process_killed_callback: Callable[[str], None] = None):
        self.blocked_exe_names: set[str] = set()
        self.running = False
        self.thread = None
        self.callback = on_process_killed_callback
        self.lock = threading.Lock()

    def update_blocked_apps(self, app_list: List[Dict]):
        """Atualiza a lista de nomes de executáveis bloqueados (ex: ['discord.exe', 'spotify.exe'])."""
        with self.lock:
            self.blocked_exe_names.clear()
            for app in app_list:
                if app.get("enabled", False):
                    exe_name = app.get("exe_name", "").strip().lower()
                    if not exe_name and app.get("exe_path"):
                        exe_name = os.path.basename(app["exe_path"]).strip().lower()
                    if exe_name:
                        self.blocked_exe_names.add(exe_name)

    def start(self):
        """Inicia a thread de monitoramento contínuo."""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._watch_loop, daemon=True)
            self.thread.start()

    def stop(self):
        """Para a thread de monitoramento."""
        self.running = False

    def _watch_loop(self):
        while self.running:
            try:
                with self.lock:
                    targets = set(self.blocked_exe_names)

                if targets:
                    for proc in psutil.process_iter(['name', 'pid']):
                        try:
                            pname = proc.info['name'].lower() if proc.info['name'] else ''
                            if pname in targets:
                                proc.kill()
                                if self.callback:
                                    self.callback(pname)
                        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                            continue
            except Exception as e:
                print(f"[AppBlockerWatcher] Erro no loop de monitoramento: {e}")

            time.sleep(1.2)


def set_firewall_block_rule(app_name: str, exe_path: str, block: bool) -> bool:
    """
    Cria ou remove uma regra de bloqueio de tráfego de saída no Windows Firewall
    usando o comando nativo 'netsh advfirewall'.
    """
    if not exe_path or not os.path.exists(exe_path):
        return False

    rule_name = f"StitsBlocker_{app_name.replace(' ', '_')}"

    startupinfo = subprocess.STARTUPINFO()
    startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startupinfo.wShowWindow = 0

    try:
        # Sempre remove regra anterior com mesmo nome para evitar duplicatas
        subprocess.run(
            ["netsh", "advfirewall", "firewall", "delete", "rule", f"name={rule_name}"],
            capture_output=True,
            startupinfo=startupinfo,
            creationflags=0x08000000,
            check=False
        )

        if block:
            # Adiciona regra de bloqueio de saída
            res = subprocess.run(
                [
                    "netsh", "advfirewall", "firewall", "add", "rule",
                    f"name={rule_name}",
                    "dir=out",
                    f"program={exe_path}",
                    "action=block",
                    "enable=yes",
                    "profile=any"
                ],
                capture_output=True,
                startupinfo=startupinfo,
                creationflags=0x08000000,
                check=False
            )
            return res.returncode == 0
        return True
    except Exception as e:
        print(f"[AppBlocker] Erro ao manipular Firewall: {e}")
        return False


def get_running_user_apps() -> List[Dict]:
    """
    Retorna uma lista amigável dos programas atualmente em execução pelo usuário.
    """
    apps = []
    seen = set()

    for proc in psutil.process_iter(['name', 'exe']):
        try:
            name = proc.info['name']
            exe = proc.info['exe']
            if not name or not exe:
                continue

            # Filtra processos do sistema e duplicatas
            low_name = name.lower()
            if low_name in seen:
                continue
            
            # Ignora processos essenciais do Windows
            if low_name in ['svchost.exe', 'explorer.exe', 'csrss.exe', 'winlogon.exe', 'taskmgr.exe', 'conhost.exe', 'cmd.exe', 'powershell.exe']:
                continue

            if os.path.exists(exe):
                seen.add(low_name)
                apps.append({
                    "name": name.replace(".exe", "").title(),
                    "exe_name": low_name,
                    "exe_path": exe
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return sorted(apps, key=lambda x: x["name"])
