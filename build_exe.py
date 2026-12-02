"""
Stits Blocker - Automated PyInstaller Build Script
Compila a aplicação completa em um único arquivo executável Windows (.exe).
"""
import os
import sys
import subprocess
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "src")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DIST_DIR = os.path.join(BASE_DIR, "dist")
BUILD_DIR = os.path.join(BASE_DIR, "build")
ICON_PATH = os.path.join(ASSETS_DIR, "icon.ico")


# Configura encoding UTF-8 no Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def build():
    print("=" * 60)
    print(">>> INICIANDO COMPILACAO DO STITS BLOCKER (.EXE)")
    print("=" * 60)

    # Garante ícone
    if not os.path.exists(ICON_PATH):
        print("Gerando ícone do aplicativo...")
        from create_icon import generate_ico
        generate_ico()

    # Comando PyInstaller
    cmd = [
        sys.executable,
        "-m", "PyInstaller",
        "--noconfirm",
        "--clean",
        "--onefile",
        "--noconsole",
        f"--icon={ICON_PATH}",
        f"--name=StitsBlocker",
        f"--add-data={ASSETS_DIR};assets",
        "--collect-all", "customtkinter",
        "--collect-all", "pystray",
        "--collect-all", "PIL",
        "--collect-all", "dnslib",
        "--uac-admin",  # Força solicitação de Administrador nativa no Windows
        os.path.join(SRC_DIR, "app.py")
    ]

    print(f"Executando comando: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=BASE_DIR)

    if result.returncode == 0:
        exe_output = os.path.join(DIST_DIR, "StitsBlocker.exe")
        print("\n" + "=" * 60)
        print("[SUCCESS] COMPILACAO CONCLUIDA COM SUCESSO!")
        print(f"[OUTPUT] Executavel gerado em: {exe_output}")
        if os.path.exists(exe_output):
            size_mb = os.path.getsize(exe_output) / (1024 * 1024)
            print(f"[SIZE] Tamanho do arquivo: {size_mb:.2f} MB")
        print("=" * 60)
    else:
        print("\n[ERROR] Falha na compilacao do executavel.")
        sys.exit(1)


if __name__ == "__main__":
    build()
