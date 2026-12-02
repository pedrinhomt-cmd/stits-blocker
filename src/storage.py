"""
Stits Blocker - Storage & Config Persistence
Gerencia o salvamento e carregamento das listas de bloqueio e configurações do usuário.
"""
import os
import json
import uuid
from typing import Dict, List, Any
from datetime import datetime

CONFIG_DIR = os.path.join(os.environ.get("LOCALAPPDATA", "C:"), "StitsBlocker")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")

DEFAULT_CONFIG: Dict[str, Any] = {
    "sites": [
        {
            "id": "instagram",
            "name": "Instagram",
            "domain": "instagram.com",
            "enabled": True,
            "category": "Redes Sociais",
            "added_at": datetime.now().isoformat()
        },
        {
            "id": "facebook",
            "name": "Facebook",
            "domain": "facebook.com",
            "enabled": True,
            "category": "Redes Sociais",
            "added_at": datetime.now().isoformat()
        },
        {
            "id": "tiktok",
            "name": "TikTok",
            "domain": "tiktok.com",
            "enabled": True,
            "category": "Redes Sociais",
            "added_at": datetime.now().isoformat()
        }
    ],
    "apps": [
        {
            "id": "discord_default",
            "name": "Discord",
            "exe_name": "discord.exe",
            "exe_path": "",
            "enabled": False,
            "mode": "PROCESS",
            "added_at": datetime.now().isoformat()
        }
    ],
    "focus_session": {
        "active": False,
        "end_timestamp": 0,
        "duration_minutes": 0
    },
    "settings": {
        "start_with_windows": False,
        "minimize_to_tray": True,
        "password_enabled": False,
        "password_hash": "",
        "appearance_mode": "light",
        "dns_server_enabled": True
    }
}


class ConfigStorage:
    def __init__(self):
        self.config: Dict[str, Any] = self._load()

    def _load(self) -> Dict[str, Any]:
        try:
            os.makedirs(CONFIG_DIR, exist_ok=True)
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Merge com default para novas chaves
                    merged = DEFAULT_CONFIG.copy()
                    merged.update(data)
                    return merged
        except Exception as e:
            print(f"[Storage] Erro ao carregar config: {e}")

        # Salva o padrão inicial
        self._save(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()

    def _save(self, data: Dict[str, Any] = None):
        if data is None:
            data = self.config
        try:
            os.makedirs(CONFIG_DIR, exist_ok=True)
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"[Storage] Erro ao salvar config: {e}")

    def get_sites(self) -> List[Dict]:
        return self.config.get("sites", [])

    def add_site(self, name: str, domain: str, category: str = "Personalizado") -> Dict:
        sites = self.get_sites()
        # Verifica se já existe
        for s in sites:
            if s["domain"].lower() == domain.lower():
                s["enabled"] = True
                self._save()
                return s

        new_site = {
            "id": str(uuid.uuid4())[:8],
            "name": name.strip() or domain,
            "domain": domain.lower(),
            "enabled": True,
            "category": category,
            "added_at": datetime.now().isoformat()
        }
        sites.append(new_site)
        self.config["sites"] = sites
        self._save()
        return new_site

    def toggle_site(self, site_id: str, enabled: bool) -> bool:
        sites = self.get_sites()
        for s in sites:
            if s["id"] == site_id:
                s["enabled"] = enabled
                self._save()
                return True
        return False

    def remove_site(self, site_id: str) -> bool:
        sites = self.get_sites()
        filtered = [s for s in sites if s["id"] != site_id]
        if len(filtered) != len(sites):
            self.config["sites"] = filtered
            self._save()
            return True
        return False

    def set_all_sites_enabled(self, enabled: bool):
        for s in self.config.get("sites", []):
            s["enabled"] = enabled
        self._save()

    def get_apps(self) -> List[Dict]:
        return self.config.get("apps", [])

    def add_app(self, name: str, exe_name: str, exe_path: str = "", mode: str = "PROCESS") -> Dict:
        apps = self.get_apps()
        low_exe = exe_name.lower()
        for a in apps:
            if a.get("exe_name", "").lower() == low_exe:
                a["enabled"] = True
                if exe_path:
                    a["exe_path"] = exe_path
                self._save()
                return a

        new_app = {
            "id": str(uuid.uuid4())[:8],
            "name": name.strip() or exe_name,
            "exe_name": low_exe,
            "exe_path": exe_path,
            "enabled": True,
            "mode": mode,
            "added_at": datetime.now().isoformat()
        }
        apps.append(new_app)
        self.config["apps"] = apps
        self._save()
        return new_app

    def toggle_app(self, app_id: str, enabled: bool) -> bool:
        apps = self.get_apps()
        for a in apps:
            if a["id"] == app_id:
                a["enabled"] = enabled
                self._save()
                return True
        return False

    def remove_app(self, app_id: str) -> bool:
        apps = self.get_apps()
        filtered = [a for a in apps if a["id"] != app_id]
        if len(filtered) != len(apps):
            self.config["apps"] = filtered
            self._save()
            return True
        return False

    def set_all_apps_enabled(self, enabled: bool):
        for a in self.config.get("apps", []):
            a["enabled"] = enabled
        self._save()

    def get_focus_session(self) -> Dict:
        return self.config.get("focus_session", {"active": False, "end_timestamp": 0})

    def set_focus_session(self, active: bool, end_timestamp: float = 0, duration_minutes: int = 0):
        self.config["focus_session"] = {
            "active": active,
            "end_timestamp": end_timestamp,
            "duration_minutes": duration_minutes
        }
        self._save()

    def get_appearance_mode(self) -> str:
        return self.config.get("settings", {}).get("appearance_mode", "light")

    def set_appearance_mode(self, mode: str):
        if "settings" not in self.config:
            self.config["settings"] = {}
        self.config["settings"]["appearance_mode"] = mode
        self._save()

    def get_dns_server_enabled(self) -> bool:
        return self.config.get("settings", {}).get("dns_server_enabled", True)

    def set_dns_server_enabled(self, enabled: bool):
        if "settings" not in self.config:
            self.config["settings"] = {}
        self.config["settings"]["dns_server_enabled"] = enabled
        self._save()
