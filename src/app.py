"""
Stits Blocker - Modern Desktop GUI (CustomTkinter)
Interface gráfica moderna em CustomTkinter com:
- Tipografia ampliada e altamente legível (Segoe UI)
- Bloqueador de Sites & Redes Sociais
- Bloqueador de Apps Desktop (.exe)
- Servidor DNS Wi-Fi para Celulares & Rede
- Modo Foco / Pomodoro
- Diagnóstico, Backup & Live Logs
- Suporte nativo a Modo Claro, Modo Escuro e Padrão Windows
"""
import os
import sys

# Garante importação dos módulos locais em qualquer ambiente
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import time
import threading
from typing import Dict, Any, Optional
from tkinter import filedialog, messagebox
import customtkinter as ctk

from security import is_admin, request_admin_elevation, ensure_hosts_backup, restore_original_hosts
from blocker_core import normalize_domain, sync_hosts_file, flush_dns, HOSTS_PATH
from app_blocker import AppBlockerWatcher, set_firewall_block_rule, get_running_user_apps
from presets import PRESET_SITES, PRESET_APPS
from storage import ConfigStorage
from tray import SystemTrayManager
from dns_server import LocalDnsServer, get_local_ip

# Configurações de tema base
ctk.set_default_color_theme("blue")

# Design Tokens (Suporte a Tuplas: (Light Mode, Dark Mode))
COLOR_BG = ("#F1F5F9", "#0B0F19")
COLOR_SIDEBAR = ("#FFFFFF", "#0F172A")
COLOR_CARD = ("#FFFFFF", "#131C31")
COLOR_CARD_INNER = ("#F8FAFC", "#0B0F19")
COLOR_CARD_HOVER = ("#E2E8F0", "#1E293B")
COLOR_BORDER = ("#E2E8F0", "#1E293B")
COLOR_INPUT_BG = ("#FFFFFF", "#020617")
COLOR_INPUT_BORDER = ("#CBD5E1", "#334155")

# Textos
COLOR_TEXT_PRIMARY = ("#0F172A", "#FFFFFF")
COLOR_TEXT_MUTED = ("#475569", "#94A3B8")

# Cores de Destaque
COLOR_CYAN = ("#0284C7", "#06B6D4")
COLOR_CYAN_HOVER = ("#0369A1", "#0891B2")
COLOR_VIOLET = ("#7C3AED", "#8B5CF6")
COLOR_EMERALD = ("#059669", "#10B981")
COLOR_ROSE = ("#E11D48", "#F43F5E")
COLOR_AMBER = ("#D97706", "#F59E0B")

# Tipografia Global de Alta Legibilidade
FONT_NAME = "Segoe UI"
FONT_MONO_NAME = "Consolas"


class StitsBlockerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Verifica e solicita privilégios de Administrador
        if not is_admin():
            print("[StitsBlocker] Solicitando elevação UAC...")
            request_admin_elevation()

        # Garante backup do hosts
        ensure_hosts_backup()

        # Inicializa Storage
        self.storage = ConfigStorage()

        # Aplica Modo de Aparência Salvo
        saved_mode = self.storage.get_appearance_mode()
        ctk.set_appearance_mode(saved_mode)

        # Janela Principal com dimensões confortáveis
        self.title("Stits Blocker • Guardião de Foco & Rede Local (Wi-Fi)")
        self.geometry("1080x760")
        self.minsize(980, 680)
        self.configure(fg_color=COLOR_BG)

        # Configura Ícone da Janela
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if not getattr(sys, 'frozen', False) else os.path.dirname(sys.executable)
        icon_path = os.path.join(base_dir, "assets", "icon.ico")
        if not os.path.exists(icon_path):
            icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "icon.ico")
        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

        # Watcher de Aplicativos
        self.app_watcher = AppBlockerWatcher(on_process_killed_callback=self._on_app_killed)
        self.app_watcher.update_blocked_apps(self.storage.get_apps())
        self.app_watcher.start()

        # Servidor DNS Local para Celulares & Rede Wi-Fi
        self.dns_server = LocalDnsServer(on_query_callback=self._on_dns_query_received)
        self._sync_dns_server_blocked_domains()
        if self.storage.get_dns_server_enabled():
            self.dns_server.start()

        # Timer de Modo Foco
        self.focus_running = False
        self.focus_remaining = 0
        self.focus_thread = None

        # Sincroniza hosts inicial
        self._sync_hosts()

        # Constrói UI
        self._build_layout()

        # Inicia System Tray
        self.tray = SystemTrayManager(
            on_show_window=self._show_window_from_tray,
            on_block_all=self._block_all,
            on_unblock_all=self._unblock_all,
            on_exit=self._exit_app
        )
        self.tray.start()

        # Intercepta evento de fechar janela para minimizar na bandeja
        self.protocol("WM_DELETE_WINDOW", self._on_close_window)

        # Log inicial
        self.log_event("Sistema inicializado com sucesso. Privilégios de Administrador ativos.")
        if self.dns_server.running:
            self.log_event(f"📡 Servidor DNS Ativo em {self.dns_server.local_ip}:53 (Pronto para bloquear celulares)")

    def _build_layout(self):
        # Grid Principal: Sidebar (esquerda) + Conteúdo (direita)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # =========================================================
        # SIDEBAR ESQUERDA
        # =========================================================
        self.sidebar = ctk.CTkFrame(self, width=265, corner_radius=0, fg_color=COLOR_SIDEBAR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(6, weight=1)

        # Logo / Brand
        brand_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand_frame.grid(row=0, column=0, padx=20, pady=(24, 18), sticky="w")

        logo_title = ctk.CTkLabel(
            brand_frame,
            text="🛡️ Stits Blocker",
            font=ctk.CTkFont(family=FONT_NAME, size=22, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        logo_title.pack(anchor="w")

        logo_sub = ctk.CTkLabel(
            brand_frame,
            text="Network & Desktop Defense",
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            text_color=COLOR_CYAN
        )
        logo_sub.pack(anchor="w", pady=(2, 0))

        # Botões de Navegação com fontes ampliadas e altura confortável
        self.btn_tab_sites = self._create_nav_button("🌐  Bloqueador de Sites", self._show_tab_sites, 1)
        self.btn_tab_apps = self._create_nav_button("💻  Bloqueador de Apps", self._show_tab_apps, 2)
        self.btn_tab_dns = self._create_nav_button("📡  DNS Wi-Fi (Celulares)", self._show_tab_dns, 3)
        self.btn_tab_focus = self._create_nav_button("⏱️  Modo Foco & Timer", self._show_tab_focus, 4)
        self.btn_tab_security = self._create_nav_button("⚙️  Config & Backup", self._show_tab_security, 5)

        # Seletor de Tema (Modo Claro / Escuro / Windows)
        theme_frame = ctk.CTkFrame(self.sidebar, fg_color=COLOR_CARD_INNER, corner_radius=14)
        theme_frame.grid(row=7, column=0, padx=14, pady=(0, 12), sticky="ew")

        theme_lbl = ctk.CTkLabel(
            theme_frame,
            text="🎨 Tema da Interface:",
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        theme_lbl.pack(anchor="w", padx=14, pady=(10, 6))

        curr_mode = self.storage.get_appearance_mode()
        curr_val_map = {"light": "☀️ Claro", "dark": "🌙 Escuro", "system": "💻 Windows"}
        curr_display = curr_val_map.get(curr_mode, "☀️ Claro")

        self.theme_segment = ctk.CTkSegmentedButton(
            theme_frame,
            values=["☀️ Claro", "🌙 Escuro", "💻 Windows"],
            command=self._on_change_theme,
            font=ctk.CTkFont(family=FONT_NAME, size=12, weight="bold"),
            selected_color=COLOR_CYAN,
            selected_hover_color=COLOR_CYAN_HOVER,
            unselected_color=COLOR_CARD,
            unselected_hover_color=COLOR_CARD_HOVER,
            text_color=COLOR_TEXT_PRIMARY,
            height=36
        )
        self.theme_segment.set(curr_display)
        self.theme_segment.pack(fill="x", padx=10, pady=(0, 10))

        # Status Badge no rodapé da sidebar
        status_frame = ctk.CTkFrame(self.sidebar, fg_color=COLOR_CARD_INNER, corner_radius=14)
        status_frame.grid(row=8, column=0, padx=14, pady=(0, 18), sticky="ew")

        status_lbl = ctk.CTkLabel(
            status_frame,
            text="● Sistema & DNS Ativos",
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            text_color=COLOR_EMERALD
        )
        status_lbl.pack(pady=(12, 2))

        admin_badge = ctk.CTkLabel(
            status_frame,
            text=f"IP: {self.dns_server.local_ip}",
            font=ctk.CTkFont(family=FONT_NAME, size=12, weight="bold"),
            text_color=COLOR_TEXT_MUTED
        )
        admin_badge.pack(pady=(0, 12))

        # =========================================================
        # CONTEÚDO PRINCIPAL (DIREITA)
        # =========================================================
        self.content_container = ctk.CTkFrame(self, fg_color="transparent")
        self.content_container.grid(row=0, column=1, sticky="nsew", padx=24, pady=20)
        self.content_container.grid_columnconfigure(0, weight=1)
        self.content_container.grid_rowconfigure(1, weight=1)

        # Top Bar Global com Controles Rápidos
        self._build_topbar()

        # Frames das Abas
        self.tab_sites_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        self.tab_apps_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        self.tab_dns_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        self.tab_focus_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        self.tab_security_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")

        self._build_tab_sites()
        self._build_tab_apps()
        self._build_tab_dns()
        self._build_tab_focus()
        self._build_tab_security()

        # Exibe aba inicial
        self._show_tab_sites()

    def _on_change_theme(self, choice: str):
        mode_map = {"☀️ Claro": "light", "🌙 Escuro": "dark", "💻 Windows": "system"}
        mode = mode_map.get(choice, "light")
        ctk.set_appearance_mode(mode)
        self.storage.set_appearance_mode(mode)
        self.log_event(f"Tema alterado para: {choice}")
        self._refresh_active_tab_button()

    def _create_nav_button(self, text, command, row):
        btn = ctk.CTkButton(
            self.sidebar,
            text=text,
            command=command,
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            fg_color="transparent",
            text_color=COLOR_TEXT_PRIMARY,
            hover_color=COLOR_CARD_HOVER,
            anchor="w",
            height=46,
            corner_radius=10
        )
        btn.grid(row=row, column=0, padx=12, pady=4, sticky="ew")
        return btn

    def _build_topbar(self):
        topbar = ctk.CTkFrame(self.content_container, fg_color=COLOR_SIDEBAR, corner_radius=16, height=66)
        topbar.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        topbar.grid_columnconfigure(0, weight=1)

        title_box = ctk.CTkFrame(topbar, fg_color="transparent")
        title_box.grid(row=0, column=0, padx=18, pady=12, sticky="w")

        self.lbl_topbar_title = ctk.CTkLabel(
            title_box,
            text="Bloqueador de Sites e Redes Sociais",
            font=ctk.CTkFont(family=FONT_NAME, size=18, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        self.lbl_topbar_title.pack(anchor="w")

        btn_box = ctk.CTkFrame(topbar, fg_color="transparent")
        btn_box.grid(row=0, column=1, padx=16, pady=10, sticky="e")

        btn_block_all = ctk.CTkButton(
            btn_box,
            text="🔴 Bloquear Todos",
            command=self._block_all,
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            fg_color=COLOR_ROSE,
            hover_color="#BE123C",
            text_color="#FFFFFF",
            width=145,
            height=40,
            corner_radius=10
        )
        btn_block_all.pack(side="left", padx=5)

        btn_unblock_all = ctk.CTkButton(
            btn_box,
            text="🟢 Desbloquear Todos",
            command=self._unblock_all,
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            fg_color=COLOR_EMERALD,
            hover_color="#047857",
            text_color="#FFFFFF",
            width=160,
            height=40,
            corner_radius=10
        )
        btn_unblock_all.pack(side="left", padx=5)

    # =========================================================
    # ABA 1: SITES & REDES SOCIAIS
    # =========================================================
    def _build_tab_sites(self):
        frame = self.tab_sites_frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)

        # 1. Campo de Adicionar Site
        input_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=16)
        input_card.grid(row=0, column=0, sticky="ew", pady=(0, 16), padx=2)
        input_card.grid_columnconfigure(0, weight=1)

        self.entry_site = ctk.CTkEntry(
            input_card,
            placeholder_text="Digite o link ou domínio (ex: instagram.com, netflix.com, tiktok.com, bet365.com)...",
            font=ctk.CTkFont(family=FONT_NAME, size=14),
            fg_color=COLOR_INPUT_BG,
            border_color=COLOR_INPUT_BORDER,
            text_color=COLOR_TEXT_PRIMARY,
            height=48,
            corner_radius=10
        )
        self.entry_site.grid(row=0, column=0, padx=(18, 12), pady=14, sticky="ew")
        self.entry_site.bind("<Return>", lambda e: self._on_add_custom_site())

        btn_add = ctk.CTkButton(
            input_card,
            text="+ Bloquear Site",
            command=self._on_add_custom_site,
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            fg_color=COLOR_CYAN,
            hover_color=COLOR_CYAN_HOVER,
            text_color="#FFFFFF",
            height=48,
            width=150,
            corner_radius=10
        )
        btn_add.grid(row=0, column=1, padx=(0, 18), pady=14)

        # 2. Atalhos Rápidos (Presets)
        preset_card = ctk.CTkFrame(frame, fg_color=COLOR_SIDEBAR, corner_radius=16)
        preset_card.grid(row=1, column=0, sticky="ew", pady=(0, 16), padx=2)

        preset_title = ctk.CTkLabel(
            preset_card,
            text="⚡ Atalhos Rápidos de Redes Sociais & Distrações:",
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        preset_title.pack(anchor="w", padx=18, pady=(12, 6))

        preset_btn_scroll = ctk.CTkScrollableFrame(preset_card, orientation="horizontal", height=54, fg_color="transparent")
        preset_btn_scroll.pack(fill="x", padx=12, pady=(0, 12))

        for p in PRESET_SITES:
            btn = ctk.CTkButton(
                preset_btn_scroll,
                text=f"{p['icon']} {p['name']}",
                command=lambda site=p: self._add_preset_site(site),
                font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
                fg_color=COLOR_CARD_INNER,
                hover_color=COLOR_CARD_HOVER,
                text_color=COLOR_TEXT_PRIMARY,
                height=36,
                corner_radius=8
            )
            btn.pack(side="left", padx=5)

        # 3. Lista Rolável de Sites Bloqueados
        self.sites_scroll = ctk.CTkScrollableFrame(
            frame,
            fg_color=COLOR_CARD,
            corner_radius=16,
            label_text="Lista de Sites Gerenciados (Ligue/Desligue individualmente)",
            label_font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            label_text_color=COLOR_TEXT_PRIMARY
        )
        self.sites_scroll.grid(row=2, column=0, sticky="nsew", padx=2)
        self.sites_scroll.grid_columnconfigure(0, weight=1)

        self._refresh_sites_list()

    def _refresh_sites_list(self):
        for widget in self.sites_scroll.winfo_children():
            widget.destroy()

        sites = self.storage.get_sites()
        if not sites:
            empty_lbl = ctk.CTkLabel(
                self.sites_scroll,
                text="Nenhum site na lista. Adicione um domínio acima para começar!",
                font=ctk.CTkFont(family=FONT_NAME, size=14),
                text_color=COLOR_TEXT_MUTED
            )
            empty_lbl.pack(pady=40)
            return

        for site in sites:
            card = ctk.CTkFrame(self.sites_scroll, fg_color=COLOR_CARD_INNER, corner_radius=12)
            card.pack(fill="x", pady=6, padx=8)
            card.grid_columnconfigure(1, weight=1)

            status_icon = "🔴" if site.get("enabled", True) else "⚪"
            status_lbl = ctk.CTkLabel(card, text=status_icon, font=ctk.CTkFont(size=16))
            status_lbl.grid(row=0, column=0, padx=(16, 10), pady=14)

            info_frame = ctk.CTkFrame(card, fg_color="transparent")
            info_frame.grid(row=0, column=1, sticky="w", pady=10)

            name_lbl = ctk.CTkLabel(
                info_frame,
                text=site.get("name", site["domain"]),
                font=ctk.CTkFont(family=FONT_NAME, size=15, weight="bold"),
                text_color=COLOR_TEXT_PRIMARY
            )
            name_lbl.pack(anchor="w")

            domain_sub = ctk.CTkLabel(
                info_frame,
                text=f"{site['domain']}  •  {site.get('category', 'Personalizado')}",
                font=ctk.CTkFont(family=FONT_NAME, size=13),
                text_color=COLOR_TEXT_MUTED
            )
            domain_sub.pack(anchor="w", pady=(2, 0))

            switch = ctk.CTkSwitch(
                card,
                text="Bloqueado" if site.get("enabled", True) else "Liberado",
                command=lambda s=site: self._on_toggle_site(s),
                font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
                text_color=COLOR_TEXT_PRIMARY,
                progress_color=COLOR_ROSE,
                button_color=COLOR_CYAN,
                button_hover_color=COLOR_CYAN_HOVER
            )
            if site.get("enabled", True):
                switch.select()
            else:
                switch.deselect()
            switch.grid(row=0, column=2, padx=14)

            btn_del = ctk.CTkButton(
                card,
                text="🗑️",
                command=lambda s_id=site["id"]: self._on_delete_site(s_id),
                width=38,
                height=38,
                fg_color="transparent",
                hover_color=COLOR_CARD_HOVER,
                text_color=COLOR_ROSE,
                font=ctk.CTkFont(size=15)
            )
            btn_del.grid(row=0, column=3, padx=(0, 14))

    def _on_add_custom_site(self):
        text = self.entry_site.get().strip()
        if not text:
            return

        domain = normalize_domain(text)
        if not domain or "." not in domain:
            messagebox.showwarning("Domínio Inválido", "Por favor, digite um domínio válido (ex: instagram.com).")
            return

        name = domain.split(".")[0].title()
        self.storage.add_site(name=name, domain=domain, category="Personalizado")
        self.entry_site.delete(0, "end")
        self._sync_hosts()
        self._sync_dns_server_blocked_domains()
        self._refresh_sites_list()
        self.log_event(f"Site adicionado e bloqueado: {domain}")

    def _add_preset_site(self, preset):
        self.storage.add_site(name=preset["name"], domain=preset["domain"], category=preset["category"])
        self._sync_hosts()
        self._sync_dns_server_blocked_domains()
        self._refresh_sites_list()
        self.log_event(f"Preset ativado: {preset['name']} ({preset['domain']})")

    def _on_toggle_site(self, site):
        new_state = not site.get("enabled", True)
        self.storage.toggle_site(site["id"], new_state)
        self._sync_hosts()
        self._sync_dns_server_blocked_domains()
        self._refresh_sites_list()
        state_txt = "BLOQUEADO" if new_state else "LIBERADO"
        self.log_event(f"Status alterado: {site['domain']} agora está {state_txt}")

    def _on_delete_site(self, site_id):
        self.storage.remove_site(site_id)
        self._sync_hosts()
        self._sync_dns_server_blocked_domains()
        self._refresh_sites_list()
        self.log_event("Site removido da lista.")

    # =========================================================
    # ABA 2: BLOQUEADOR DE APLICATIVOS (.EXE)
    # =========================================================
    def _build_tab_apps(self):
        frame = self.tab_apps_frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)

        action_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=16)
        action_card.grid(row=0, column=0, sticky="ew", pady=(0, 16), padx=2)

        btn_pick_file = ctk.CTkButton(
            action_card,
            text="📂 Escolher Arquivo (.exe)...",
            command=self._on_pick_exe_file,
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            fg_color=COLOR_CYAN,
            hover_color=COLOR_CYAN_HOVER,
            text_color="#FFFFFF",
            height=46,
            corner_radius=10
        )
        btn_pick_file.pack(side="left", padx=18, pady=14)

        btn_running_apps = ctk.CTkButton(
            action_card,
            text="🔍 Ver Programas em Execução...",
            command=self._on_open_running_apps_dialog,
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            fg_color=COLOR_VIOLET,
            hover_color="#6D28D9",
            text_color="#FFFFFF",
            height=46,
            corner_radius=10
        )
        btn_running_apps.pack(side="left", padx=(0, 18), pady=14)

        preset_apps_card = ctk.CTkFrame(frame, fg_color=COLOR_SIDEBAR, corner_radius=16)
        preset_apps_card.grid(row=1, column=0, sticky="ew", pady=(0, 16), padx=2)

        p_title = ctk.CTkLabel(
            preset_apps_card,
            text="⚡ Aplicativos Desktop Populares:",
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        p_title.pack(anchor="w", padx=18, pady=(12, 6))

        p_scroll = ctk.CTkScrollableFrame(preset_apps_card, orientation="horizontal", height=54, fg_color="transparent")
        p_scroll.pack(fill="x", padx=12, pady=(0, 12))

        for app_p in PRESET_APPS:
            btn = ctk.CTkButton(
                p_scroll,
                text=f"{app_p['icon']} {app_p['name']}",
                command=lambda ap=app_p: self._add_preset_app(ap),
                font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
                fg_color=COLOR_CARD_INNER,
                hover_color=COLOR_CARD_HOVER,
                text_color=COLOR_TEXT_PRIMARY,
                height=36,
                corner_radius=8
            )
            btn.pack(side="left", padx=5)

        self.apps_scroll = ctk.CTkScrollableFrame(
            frame,
            fg_color=COLOR_CARD,
            corner_radius=16,
            label_text="Aplicativos Desktop Monitorados (Process Guard Ativo)",
            label_font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            label_text_color=COLOR_TEXT_PRIMARY
        )
        self.apps_scroll.grid(row=2, column=0, sticky="nsew", padx=2)
        self.apps_scroll.grid_columnconfigure(0, weight=1)

        self._refresh_apps_list()

    def _refresh_apps_list(self):
        for widget in self.apps_scroll.winfo_children():
            widget.destroy()

        apps = self.storage.get_apps()
        if not apps:
            empty_lbl = ctk.CTkLabel(
                self.apps_scroll,
                text="Nenhum aplicativo bloqueado. Escolha um .exe acima!",
                font=ctk.CTkFont(family=FONT_NAME, size=14),
                text_color=COLOR_TEXT_MUTED
            )
            empty_lbl.pack(pady=40)
            return

        for app in apps:
            card = ctk.CTkFrame(self.apps_scroll, fg_color=COLOR_CARD_INNER, corner_radius=12)
            card.pack(fill="x", pady=6, padx=8)
            card.grid_columnconfigure(1, weight=1)

            status_icon = "🛑" if app.get("enabled", True) else "⚪"
            status_lbl = ctk.CTkLabel(card, text=status_icon, font=ctk.CTkFont(size=16))
            status_lbl.grid(row=0, column=0, padx=(16, 10), pady=14)

            info_frame = ctk.CTkFrame(card, fg_color="transparent")
            info_frame.grid(row=0, column=1, sticky="w", pady=10)

            name_lbl = ctk.CTkLabel(
                info_frame,
                text=app.get("name", app["exe_name"]),
                font=ctk.CTkFont(family=FONT_NAME, size=15, weight="bold"),
                text_color=COLOR_TEXT_PRIMARY
            )
            name_lbl.pack(anchor="w")

            path_sub = ctk.CTkLabel(
                info_frame,
                text=f"Processo: {app['exe_name']}  |  Modo: Process Killer",
                font=ctk.CTkFont(family=FONT_NAME, size=13),
                text_color=COLOR_TEXT_MUTED
            )
            path_sub.pack(anchor="w", pady=(2, 0))

            switch = ctk.CTkSwitch(
                card,
                text="Bloqueado" if app.get("enabled", True) else "Liberado",
                command=lambda a=app: self._on_toggle_app(a),
                font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
                text_color=COLOR_TEXT_PRIMARY,
                progress_color=COLOR_ROSE,
                button_color=COLOR_CYAN,
                button_hover_color=COLOR_CYAN_HOVER
            )
            if app.get("enabled", True):
                switch.select()
            else:
                switch.deselect()
            switch.grid(row=0, column=2, padx=14)

            btn_del = ctk.CTkButton(
                card,
                text="🗑️",
                command=lambda a_id=app["id"]: self._on_delete_app(a_id),
                width=38,
                height=38,
                fg_color="transparent",
                hover_color=COLOR_CARD_HOVER,
                text_color=COLOR_ROSE,
                font=ctk.CTkFont(size=15)
            )
            btn_del.grid(row=0, column=3, padx=(0, 14))

    def _on_pick_exe_file(self):
        file_path = filedialog.askopenfilename(
            title="Selecione o Executável para Bloquear",
            filetypes=[("Arquivos Executáveis", "*.exe"), ("Todos os Arquivos", "*.*")]
        )
        if file_path:
            exe_name = os.path.basename(file_path).lower()
            name = exe_name.replace(".exe", "").title()
            self.storage.add_app(name=name, exe_name=exe_name, exe_path=file_path)
            self._update_app_watcher()
            self._refresh_apps_list()
            self.log_event(f"Aplicativo adicionado para bloqueio: {name} ({exe_name})")

    def _add_preset_app(self, preset):
        self.storage.add_app(name=preset["name"], exe_name=preset["exe_name"])
        self._update_app_watcher()
        self._refresh_apps_list()
        self.log_event(f"Preset de App ativado: {preset['name']}")

    def _on_open_running_apps_dialog(self):
        running = get_running_user_apps()
        if not running:
            messagebox.showinfo("Programas", "Nenhum programa de usuário detectado no momento.")
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Programas em Execução no Windows")
        dialog.geometry("600x520")
        dialog.configure(fg_color=COLOR_BG)
        dialog.grab_set()

        lbl = ctk.CTkLabel(
            dialog,
            text="Selecione um programa para adicionar à lista de bloqueio:",
            font=ctk.CTkFont(family=FONT_NAME, size=15, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        lbl.pack(pady=(18, 10), padx=18, anchor="w")

        scroll = ctk.CTkScrollableFrame(dialog, fg_color=COLOR_CARD, corner_radius=12)
        scroll.pack(fill="both", expand=True, padx=18, pady=8)

        for app_info in running:
            row = ctk.CTkFrame(scroll, fg_color=COLOR_CARD_INNER, corner_radius=8)
            row.pack(fill="x", pady=4, padx=4)

            name_lbl = ctk.CTkLabel(
                row,
                text=f"💻 {app_info['name']} ({app_info['exe_name']})",
                font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
                text_color=COLOR_TEXT_PRIMARY
            )
            name_lbl.pack(side="left", padx=12, pady=10)

            btn_add = ctk.CTkButton(
                row,
                text="+ Bloquear",
                width=100,
                height=32,
                fg_color=COLOR_CYAN,
                hover_color=COLOR_CYAN_HOVER,
                text_color="#FFFFFF",
                font=ctk.CTkFont(family=FONT_NAME, size=12, weight="bold"),
                command=lambda info=app_info, d=dialog: self._add_running_app_and_close(info, d)
            )
            btn_add.pack(side="right", padx=12)

    def _add_running_app_and_close(self, app_info, dialog):
        self.storage.add_app(name=app_info["name"], exe_name=app_info["exe_name"], exe_path=app_info.get("exe_path", ""))
        self._update_app_watcher()
        self._refresh_apps_list()
        self.log_event(f"Programa em execução adicionado: {app_info['name']}")
        dialog.destroy()

    def _on_toggle_app(self, app):
        new_state = not app.get("enabled", True)
        self.storage.toggle_app(app["id"], new_state)
        self._update_app_watcher()
        self._refresh_apps_list()
        state_txt = "BLOQUEADO" if new_state else "LIBERADO"
        self.log_event(f"App {app['name']} agora está {state_txt}")

    def _on_delete_app(self, app_id):
        self.storage.remove_app(app_id)
        self._update_app_watcher()
        self._refresh_apps_list()
        self.log_event("Aplicativo removido da lista.")

    def _update_app_watcher(self):
        self.app_watcher.update_blocked_apps(self.storage.get_apps())

    def _on_app_killed(self, proc_name: str):
        self.log_event(f"🛑 Process Guard: Execução interrompida do app '{proc_name}'")

    # =========================================================
    # ABA 3: SERVIDOR DNS WI-FI (CELULARES & REDE)
    # =========================================================
    def _build_tab_dns(self):
        frame = self.tab_dns_frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)

        # 1. Hero Card: Status & IP do Servidor DNS
        hero_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=16)
        hero_card.grid(row=0, column=0, sticky="ew", pady=(0, 14), padx=2)
        hero_card.grid_columnconfigure(0, weight=1)

        hero_header = ctk.CTkFrame(hero_card, fg_color="transparent")
        hero_header.pack(fill="x", padx=20, pady=(18, 12))
        hero_header.grid_columnconfigure(0, weight=1)

        info_box = ctk.CTkFrame(hero_header, fg_color="transparent")
        info_box.grid(row=0, column=0, sticky="w")

        self.lbl_dns_status_badge = ctk.CTkLabel(
            info_box,
            text="🟢 SERVIDOR DNS ATIVO NA REDE LOCAL (WI-FI)",
            font=ctk.CTkFont(family=FONT_NAME, size=15, weight="bold"),
            text_color=COLOR_EMERALD
        )
        self.lbl_dns_status_badge.pack(anchor="w")

        self.lbl_dns_ip_sub = ctk.CTkLabel(
            info_box,
            text=f"Endereço IP do Computador:  {self.dns_server.local_ip}   |   Porta: 53 (UDP)",
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        self.lbl_dns_ip_sub.pack(anchor="w", pady=(4, 0))

        # Switch Ligar/Desligar DNS
        self.switch_dns_server = ctk.CTkSwitch(
            hero_header,
            text="Servidor DNS",
            command=self._on_toggle_dns_server,
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY,
            progress_color=COLOR_EMERALD,
            button_color=COLOR_CYAN,
            button_hover_color=COLOR_CYAN_HOVER
        )
        if self.dns_server.running:
            self.switch_dns_server.select()
        else:
            self.switch_dns_server.deselect()
        self.switch_dns_server.grid(row=0, column=1, sticky="e", padx=4)

        # 2. Métricas da Rede (Cards Rápidos com Números Grandes)
        metrics_row = ctk.CTkFrame(hero_card, fg_color="transparent")
        metrics_row.pack(fill="x", padx=16, pady=(0, 18))
        metrics_row.grid_columnconfigure((0, 1, 2), weight=1)

        # Card 1: Consultas Totais
        c1 = ctk.CTkFrame(metrics_row, fg_color=COLOR_CARD_INNER, corner_radius=12)
        c1.grid(row=0, column=0, padx=6, sticky="ew")
        self.lbl_metric_queries = ctk.CTkLabel(c1, text="0", font=ctk.CTkFont(family=FONT_MONO_NAME, size=32, weight="bold"), text_color=COLOR_CYAN)
        self.lbl_metric_queries.pack(pady=(12, 0))
        ctk.CTkLabel(c1, text="📊 Consultas DNS", font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"), text_color=COLOR_TEXT_MUTED).pack(pady=(2, 12))

        # Card 2: Bloqueios em Celulares
        c2 = ctk.CTkFrame(metrics_row, fg_color=COLOR_CARD_INNER, corner_radius=12)
        c2.grid(row=0, column=1, padx=6, sticky="ew")
        self.lbl_metric_blocked = ctk.CTkLabel(c2, text="0", font=ctk.CTkFont(family=FONT_MONO_NAME, size=32, weight="bold"), text_color=COLOR_ROSE)
        self.lbl_metric_blocked.pack(pady=(12, 0))
        ctk.CTkLabel(c2, text="🛑 Bloqueios no Wi-Fi", font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"), text_color=COLOR_TEXT_MUTED).pack(pady=(2, 12))

        # Card 3: Dispositivos Ativos
        c3 = ctk.CTkFrame(metrics_row, fg_color=COLOR_CARD_INNER, corner_radius=12)
        c3.grid(row=0, column=2, padx=6, sticky="ew")
        self.lbl_metric_clients = ctk.CTkLabel(c3, text="0", font=ctk.CTkFont(family=FONT_MONO_NAME, size=32, weight="bold"), text_color=COLOR_VIOLET)
        self.lbl_metric_clients.pack(pady=(12, 0))
        ctk.CTkLabel(c3, text="📱 Celulares / Dispositivos", font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"), text_color=COLOR_TEXT_MUTED).pack(pady=(2, 12))

        # 3. Guia Rápido com tipografia ampliada e clara
        guide_card = ctk.CTkFrame(frame, fg_color=COLOR_SIDEBAR, corner_radius=16)
        guide_card.grid(row=1, column=0, sticky="ew", pady=(0, 14), padx=2)

        g_title = ctk.CTkLabel(
            guide_card,
            text="💡 Como Proteger Todos os Celulares da Casa/Escritório (Sem Mexer Neles):",
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        g_title.pack(anchor="w", padx=20, pady=(14, 6))

        instructions = (
            f"1. Acesse o painel do seu Roteador Wi-Fi no navegador (ex: http://192.168.1.1 ou http://192.168.0.1)\n"
            f"2. Vá na aba 'DHCP' ou 'Rede / DNS' e altere o Servidor DNS Primário para:   {self.dns_server.local_ip}\n"
            f"3. Salve as alterações. Pronto! Qualquer celular que conectar no Wi-Fi terá redes sociais e sites bloqueados na hora."
        )
        g_desc = ctk.CTkLabel(
            guide_card,
            text=instructions,
            font=ctk.CTkFont(family=FONT_NAME, size=13),
            text_color=COLOR_TEXT_PRIMARY,
            justify="left"
        )
        g_desc.pack(anchor="w", padx=20, pady=(0, 14))

        # 4. Live Monitor de Consultas DNS dos Celulares
        feed_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=16)
        feed_card.grid(row=2, column=0, sticky="nsew", padx=2)
        feed_card.grid_columnconfigure(0, weight=1)
        feed_card.grid_rowconfigure(1, weight=1)

        f_header = ctk.CTkLabel(
            feed_card,
            text="📡 Live Feed: Consultas DNS dos Celulares & Dispositivos no Wi-Fi:",
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        f_header.grid(row=0, column=0, padx=18, pady=(14, 6), sticky="w")

        self.dns_feed_textbox = ctk.CTkTextbox(
            feed_card,
            fg_color=("#0F172A", "#020617"),
            text_color=("#38BDF8", "#06B6D4"),
            font=ctk.CTkFont(family=FONT_MONO_NAME, size=13),
            corner_radius=10
        )
        self.dns_feed_textbox.grid(row=1, column=0, sticky="nsew", padx=18, pady=(0, 16))

    def _on_toggle_dns_server(self):
        if self.switch_dns_server.get():
            started = self.dns_server.start()
            if started:
                self.storage.set_dns_server_enabled(True)
                self.lbl_dns_status_badge.configure(text="🟢 SERVIDOR DNS ATIVO NA REDE LOCAL (WI-FI)", text_color=COLOR_EMERALD)
                self.log_event(f"📡 Servidor DNS ativado com sucesso em {self.dns_server.local_ip}:53")
            else:
                self.switch_dns_server.deselect()
                messagebox.showerror("Erro DNS", "Não foi possível vincular à porta 53 UDP. Verifique permissões de Administrador.")
        else:
            self.dns_server.stop()
            self.storage.set_dns_server_enabled(False)
            self.lbl_dns_status_badge.configure(text="⚪ SERVIDOR DNS PAUSADO", text_color=COLOR_TEXT_MUTED)
            self.log_event("📡 Servidor DNS pausado pelo usuário.")

    def _on_dns_query_received(self, event: Dict[str, Any]):
        def update_ui():
            self.lbl_metric_queries.configure(text=str(self.dns_server.stats["total_queries"]))
            self.lbl_metric_blocked.configure(text=str(self.dns_server.stats["total_blocked"]))
            self.lbl_metric_clients.configure(text=str(len(self.dns_server.stats["active_clients"])))

            status_symbol = "🛑 [BLOQUEADO]" if event["blocked"] else "🟢 [PERMITIDO]"
            line = f"[{event['timestamp']}] {status_symbol} Dispositivo: {event['client_ip']} -> {event['domain']}\n"
            if hasattr(self, "dns_feed_textbox"):
                self.dns_feed_textbox.insert("end", line)
                self.dns_feed_textbox.see("end")

        self.after(0, update_ui)

    def _sync_dns_server_blocked_domains(self):
        sites = self.storage.get_sites()
        enabled_domains = [s["domain"] for s in sites if s.get("enabled", True)]
        self.dns_server.update_blocked_domains(enabled_domains)

    # =========================================================
    # ABA 4: MODO FOCO & POMODORO
    # =========================================================
    def _build_tab_focus(self):
        frame = self.tab_focus_frame
        frame.grid_columnconfigure(0, weight=1)

        timer_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=20)
        timer_card.pack(fill="x", padx=4, pady=10)

        t_title = ctk.CTkLabel(
            timer_card,
            text="⏱️ Sessão de Foco Imersivo (Temporizador)",
            font=ctk.CTkFont(family=FONT_NAME, size=18, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        t_title.pack(pady=(22, 8))

        t_desc = ctk.CTkLabel(
            timer_card,
            text="Ativa todos os bloqueios de sites e apps durante a contagem e desbloqueia automaticamente ao término.",
            font=ctk.CTkFont(family=FONT_NAME, size=13),
            text_color=COLOR_TEXT_MUTED
        )
        t_desc.pack(pady=(0, 20))

        # Mostrador Grande de Tempo
        self.lbl_countdown = ctk.CTkLabel(
            timer_card,
            text="00:25:00",
            font=ctk.CTkFont(family=FONT_MONO_NAME, size=64, weight="bold"),
            text_color=COLOR_CYAN
        )
        self.lbl_countdown.pack(pady=12)

        # Botões de Tempo Pré-definido
        preset_time_frame = ctk.CTkFrame(timer_card, fg_color="transparent")
        preset_time_frame.pack(pady=18)

        times = [
            ("🍅 25 min (Pomodoro)", 25),
            ("📚 45 min (Estudo)", 45),
            ("🧠 1h 30m (Deep Work)", 90),
            ("⚡ 4 horas (Turno)", 240)
        ]

        for label, mins in times:
            btn = ctk.CTkButton(
                preset_time_frame,
                text=label,
                command=lambda m=mins: self._set_focus_minutes(m),
                font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
                fg_color=COLOR_CARD_INNER,
                hover_color=COLOR_CARD_HOVER,
                text_color=COLOR_TEXT_PRIMARY,
                height=40,
                corner_radius=8
            )
            btn.pack(side="left", padx=6)

        # Botão de Ação (Iniciar / Cancelar)
        action_btn_frame = ctk.CTkFrame(timer_card, fg_color="transparent")
        action_btn_frame.pack(pady=(12, 26))

        self.btn_focus_action = ctk.CTkButton(
            action_btn_frame,
            text="🚀 Iniciar Sessão de Foco",
            command=self._toggle_focus_session,
            font=ctk.CTkFont(family=FONT_NAME, size=15, weight="bold"),
            fg_color=COLOR_EMERALD,
            hover_color="#047857",
            text_color="#FFFFFF",
            height=50,
            width=260,
            corner_radius=12
        )
        self.btn_focus_action.pack()

    def _set_focus_minutes(self, mins: int):
        if self.focus_running:
            return
        self.focus_remaining = mins * 60
        self._update_countdown_display()

    def _update_countdown_display(self):
        hours = self.focus_remaining // 3600
        minutes = (self.focus_remaining % 3600) // 60
        seconds = self.focus_remaining % 60
        if hours > 0:
            txt = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            txt = f"{minutes:02d}:{seconds:02d}"
        self.lbl_countdown.configure(text=txt)

    def _toggle_focus_session(self):
        if not self.focus_running:
            if self.focus_remaining <= 0:
                self.focus_remaining = 25 * 60

            self.focus_running = True
            self.btn_focus_action.configure(text="🛑 Encerrar Sessão", fg_color=COLOR_ROSE, hover_color="#BE123C")
            
            # Ativa todos os bloqueios
            self.storage.set_all_sites_enabled(True)
            self.storage.set_all_apps_enabled(True)
            self._sync_hosts()
            self._sync_dns_server_blocked_domains()
            self._update_app_watcher()
            self._refresh_sites_list()
            self._refresh_apps_list()

            self.log_event("🔥 Modo Foco INICIADO! Todos os bloqueios foram ativados.")

            self.focus_thread = threading.Thread(target=self._focus_loop, daemon=True)
            self.focus_thread.start()
        else:
            self.focus_running = False
            self.btn_focus_action.configure(text="🚀 Iniciar Sessão de Foco", fg_color=COLOR_EMERALD, hover_color="#047857")
            self.log_event("Modo Foco cancelado pelo usuário.")

    def _focus_loop(self):
        while self.focus_running and self.focus_remaining > 0:
            time.sleep(1)
            self.focus_remaining -= 1
            self.after(0, self._update_countdown_display)

        if self.focus_remaining <= 0 and self.focus_running:
            self.focus_running = False
            self.after(0, self._on_focus_finished)

    def _on_focus_finished(self):
        self.btn_focus_action.configure(text="🚀 Iniciar Sessão de Foco", fg_color=COLOR_EMERALD, hover_color="#047857")
        self.lbl_countdown.configure(text="00:25:00")
        self.focus_remaining = 25 * 60
        self._unblock_all()
        messagebox.showinfo("Parabéns!", "Sessão de Foco concluída com sucesso! Os bloqueios foram liberados.")
        self.log_event("🏆 Sessão de Foco concluída! Sites e apps desbloqueados.")

    # =========================================================
    # ABA 5: CONFIGURAÇÃO, SEGURANÇA & BACKUP
    # =========================================================
    def _build_tab_security(self):
        frame = self.tab_security_frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)

        sec_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=16)
        sec_card.grid(row=0, column=0, sticky="ew", pady=(0, 16), padx=2)

        s_title = ctk.CTkLabel(
            sec_card,
            text="🛡️ Ferramentas de Sistema & Diagnóstico",
            font=ctk.CTkFont(family=FONT_NAME, size=15, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        s_title.pack(anchor="w", padx=18, pady=(16, 12))

        btn_grid = ctk.CTkFrame(sec_card, fg_color="transparent")
        btn_grid.pack(fill="x", padx=18, pady=(0, 18))

        btn_flush = ctk.CTkButton(
            btn_grid,
            text="🔄 Limpar Cache DNS (Flush)",
            command=self._manual_flush_dns,
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            fg_color=COLOR_CYAN,
            hover_color=COLOR_CYAN_HOVER,
            text_color="#FFFFFF",
            height=42,
            corner_radius=8
        )
        btn_flush.pack(side="left", padx=(0, 12))

        btn_restore = ctk.CTkButton(
            btn_grid,
            text="♻️ Restaurar Hosts Original",
            command=self._restore_hosts_dialog,
            font=ctk.CTkFont(family=FONT_NAME, size=13, weight="bold"),
            fg_color=COLOR_ROSE,
            hover_color="#BE123C",
            text_color="#FFFFFF",
            height=42,
            corner_radius=8
        )
        btn_restore.pack(side="left", padx=(0, 12))

        # Log Terminal Box
        log_card = ctk.CTkFrame(frame, fg_color=COLOR_CARD, corner_radius=16)
        log_card.grid(row=2, column=0, sticky="nsew", padx=2)
        log_card.grid_columnconfigure(0, weight=1)
        log_card.grid_rowconfigure(1, weight=1)

        log_header = ctk.CTkLabel(
            log_card,
            text="📝 Registro de Atividades em Tempo Real (Live Logs):",
            font=ctk.CTkFont(family=FONT_NAME, size=14, weight="bold"),
            text_color=COLOR_TEXT_PRIMARY
        )
        log_header.grid(row=0, column=0, padx=18, pady=(14, 6), sticky="w")

        self.log_textbox = ctk.CTkTextbox(
            log_card,
            fg_color=("#0F172A", "#020617"),
            text_color=("#38BDF8", "#06B6D4"),
            font=ctk.CTkFont(family=FONT_MONO_NAME, size=13),
            corner_radius=10
        )
        self.log_textbox.grid(row=1, column=0, sticky="nsew", padx=18, pady=(0, 16))

    def _manual_flush_dns(self):
        flush_dns()
        self.log_event("Comando 'ipconfig /flushdns' executado com sucesso.")
        messagebox.showinfo("DNS", "Cache DNS do Windows limpo com sucesso!")

    def _restore_hosts_dialog(self):
        res = messagebox.askyesno(
            "Confirmar Restauração",
            "Deseja remover todas as regras do Stits Blocker e restaurar o arquivo hosts original do Windows?"
        )
        if res:
            success = restore_original_hosts()
            flush_dns()
            self.storage.set_all_sites_enabled(False)
            self._sync_dns_server_blocked_domains()
            self._refresh_sites_list()
            if success:
                messagebox.showinfo("Sucesso", "Arquivo hosts restaurado ao estado original!")
                self.log_event("Arquivo hosts restaurado com sucesso.")
            else:
                messagebox.showerror("Erro", "Não foi possível restaurar o backup.")

    def log_event(self, text: str):
        timestamp = time.strftime("[%H:%M:%S]")
        log_line = f"{timestamp} {text}\n"
        if hasattr(self, "log_textbox"):
            self.log_textbox.insert("end", log_line)
            self.log_textbox.see("end")
        print(log_line.strip())

    # =========================================================
    # AÇÕES GLOBAIS (SINCRONIZAÇÃO / DESBLOQUEIO)
    # =========================================================
    def _sync_hosts(self):
        sites = self.storage.get_sites()
        enabled_domains = [s["domain"] for s in sites if s.get("enabled", True)]
        success = sync_hosts_file(enabled_domains)
        if success:
            self.log_event(f"Hosts sincronizado: {len(enabled_domains)} domínios bloqueados.")
        else:
            self.log_event("Falha ao gravar no arquivo hosts (Verifique se é Admin).")

    def _block_all(self):
        self.storage.set_all_sites_enabled(True)
        self.storage.set_all_apps_enabled(True)
        self._sync_hosts()
        self._sync_dns_server_blocked_domains()
        self._update_app_watcher()
        self._refresh_sites_list()
        self._refresh_apps_list()
        self.log_event("🔴 TODOS os sites e aplicativos foram BLOQUEADOS.")

    def _unblock_all(self):
        self.storage.set_all_sites_enabled(False)
        self.storage.set_all_apps_enabled(False)
        self._sync_hosts()
        self._sync_dns_server_blocked_domains()
        self._update_app_watcher()
        self._refresh_sites_list()
        self._refresh_apps_list()
        self.log_event("🟢 TODOS os sites e aplicativos foram LIBERADOS (Desbloqueados).")

    # =========================================================
    # NAVEGAÇÃO ENTRE ABAS
    # =========================================================
    def _hide_all_tabs(self):
        self.tab_sites_frame.grid_forget()
        self.tab_apps_frame.grid_forget()
        self.tab_dns_frame.grid_forget()
        self.tab_focus_frame.grid_forget()
        self.tab_security_frame.grid_forget()

        for btn in [self.btn_tab_sites, self.btn_tab_apps, self.btn_tab_dns, self.btn_tab_focus, self.btn_tab_security]:
            btn.configure(fg_color="transparent", text_color=COLOR_TEXT_PRIMARY)

    def _refresh_active_tab_button(self):
        if hasattr(self, "_current_tab"):
            if self._current_tab == "sites":
                self.btn_tab_sites.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
            elif self._current_tab == "apps":
                self.btn_tab_apps.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
            elif self._current_tab == "dns":
                self.btn_tab_dns.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
            elif self._current_tab == "focus":
                self.btn_tab_focus.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
            elif self._current_tab == "security":
                self.btn_tab_security.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)

    def _show_tab_sites(self):
        self._current_tab = "sites"
        self._hide_all_tabs()
        self.btn_tab_sites.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
        self.lbl_topbar_title.configure(text="🌐 Bloqueador de Sites & Redes Sociais")
        self.tab_sites_frame.grid(row=1, column=0, sticky="nsew")

    def _show_tab_apps(self):
        self._current_tab = "apps"
        self._hide_all_tabs()
        self.btn_tab_apps.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
        self.lbl_topbar_title.configure(text="💻 Bloqueador de Aplicativos Desktop (.exe)")
        self.tab_apps_frame.grid(row=1, column=0, sticky="nsew")

    def _show_tab_dns(self):
        self._current_tab = "dns"
        self._hide_all_tabs()
        self.btn_tab_dns.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
        self.lbl_topbar_title.configure(text="📡 Servidor DNS Wi-Fi (Bloqueio de Celulares)")
        self.tab_dns_frame.grid(row=1, column=0, sticky="nsew")

    def _show_tab_focus(self):
        self._current_tab = "focus"
        self._hide_all_tabs()
        self.btn_tab_focus.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
        self.lbl_topbar_title.configure(text="⏱️ Modo Foco & Temporizador Pomodoro")
        self.tab_focus_frame.grid(row=1, column=0, sticky="nsew")

    def _show_tab_security(self):
        self._current_tab = "security"
        self._hide_all_tabs()
        self.btn_tab_security.configure(fg_color=COLOR_CARD_HOVER, text_color=COLOR_CYAN)
        self.lbl_topbar_title.configure(text="⚙️ Diagnóstico, Segurança & Backup")
        self.tab_security_frame.grid(row=1, column=0, sticky="nsew")

    # =========================================================
    # MINIMIZAR NA BANDEJA / SAÍDA
    # =========================================================
    def _on_close_window(self):
        self.withdraw()  # Esconde a janela
        self.log_event("Janela minimizada para a bandeja do Windows.")

    def _show_window_from_tray(self):
        self.after(0, self.deiconify)
        self.after(0, self.lift)

    def _exit_app(self):
        self.app_watcher.stop()
        if hasattr(self, "dns_server"):
            self.dns_server.stop()
        if hasattr(self, "tray"):
            self.tray.stop()
        self.quit()
        sys.exit(0)


if __name__ == "__main__":
    app = StitsBlockerApp()
    app.mainloop()
