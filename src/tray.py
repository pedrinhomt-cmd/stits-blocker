"""
Stits Blocker - System Tray Integration
Gerencia o ícone e menu de contexto ao lado do relógio do Windows (Taskbar Tray).
"""
import threading
from PIL import Image, ImageDraw
import pystray


def create_default_icon_image():
    """Gera uma imagem de ícone em memória com gradiente ciano/violeta e um escudo."""
    image = Image.new('RGBA', (64, 64), color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # Fundo circular escuro com borda ciano
    draw.ellipse((4, 4, 60, 60), fill=(15, 23, 42, 255), outline=(6, 182, 212, 255), width=3)

    # Desenha um escudo estilizado
    # Topo do escudo
    draw.polygon(
        [(18, 20), (46, 20), (46, 36), (32, 48), (18, 36)],
        fill=(6, 182, 212, 255)
    )
    # Detalhe interno
    draw.polygon(
        [(24, 24), (40, 24), (40, 34), (32, 42), (24, 34)],
        fill=(139, 92, 246, 255)
    )

    return image


class SystemTrayManager:
    def __init__(self, on_show_window, on_block_all, on_unblock_all, on_exit):
        self.on_show_window = on_show_window
        self.on_block_all = on_block_all
        self.on_unblock_all = on_unblock_all
        self.on_exit = on_exit
        self.icon = None
        self.thread = None

    def start(self):
        """Inicia a thread do System Tray."""
        image = create_default_icon_image()

        menu = pystray.Menu(
            pystray.MenuItem("Abrir Stits Blocker", self._on_show, default=True),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("🔴 Bloquear Todos", self._on_block_all),
            pystray.MenuItem("🟢 Desbloquear Todos", self._on_unblock_all),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Sair", self._on_exit)
        )

        self.icon = pystray.Icon("StitsBlocker", image, "Stits Blocker (Ativo)", menu)
        self.thread = threading.Thread(target=self.icon.run, daemon=True)
        self.thread.start()

    def _on_show(self, icon, item):
        if self.on_show_window:
            self.on_show_window()

    def _on_block_all(self, icon, item):
        if self.on_block_all:
            self.on_block_all()

    def _on_unblock_all(self, icon, item):
        if self.on_unblock_all:
            self.on_unblock_all()

    def _on_exit(self, icon, item):
        if self.icon:
            self.icon.stop()
        if self.on_exit:
            self.on_exit()

    def stop(self):
        if self.icon:
            self.icon.stop()
