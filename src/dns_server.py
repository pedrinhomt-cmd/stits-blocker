"""
Stits Blocker - High Performance Local DNS Server (Wi-Fi & Mobile Blocking)
Servidor DNS embutido para interceptar e bloquear requisições de celulares e dispositivos na rede local.
"""
import socket
import threading
import time
from typing import Set, Callable, Optional, Dict, Any
from dnslib import DNSRecord, DNSHeader, RR, A, AAAA, QTYPE, RCODE

UPSTREAM_DNS_SERVERS = ["1.1.1.1", "8.8.8.8", "1.0.0.1", "8.8.4.4"]


def get_local_ip() -> str:
    """Detecta o IP local do computador na rede Wi-Fi / Ethernet."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Conexão UDP simulada sem envio real para descobrir a interface padrão
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip


class LocalDnsServer:
    def __init__(self, on_query_callback: Optional[Callable[[Dict[str, Any]], None]] = None):
        self.on_query_callback = on_query_callback
        self.running = False
        self.socket: Optional[socket.socket] = None
        self.thread: Optional[threading.Thread] = None
        self.blocked_domains: Set[str] = set()
        self.local_ip = get_local_ip()

        # Estatísticas
        self.stats = {
            "total_queries": 0,
            "total_blocked": 0,
            "active_clients": set(),
            "started_at": None
        }

    def update_blocked_domains(self, domains: list[str]):
        """Atualiza a lista de domínios bloqueados de forma segura."""
        clean_set = set()
        for d in domains:
            d_clean = d.strip().lower()
            if d_clean:
                clean_set.add(d_clean)
                if d_clean.startswith("www."):
                    clean_set.add(d_clean[4:])
                else:
                    clean_set.add(f"www.{d_clean}")
        self.blocked_domains = clean_set

    def is_domain_blocked(self, query_domain: str) -> bool:
        """Verifica se o domínio ou qualquer subdomínio está na lista de bloqueio."""
        q = query_domain.rstrip(".").lower()
        if q in self.blocked_domains:
            return True

        parts = q.split(".")
        # Testa sufixos (ex: sub.instagram.com -> instagram.com)
        for i in range(1, len(parts) - 1):
            parent = ".".join(parts[i:])
            if parent in self.blocked_domains:
                return True
        return False

    def start(self, host: str = "0.0.0.0", port: int = 53) -> bool:
        """Inicia o servidor DNS na porta 53 UDP."""
        if self.running:
            return True

        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.socket.bind((host, port))
            self.running = True
            self.stats["started_at"] = time.time()
            self.local_ip = get_local_ip()

            self.thread = threading.Thread(target=self._server_loop, daemon=True)
            self.thread.start()
            print(f"[DnsServer] Servidor DNS Ativo em {self.local_ip}:{port} (Bloqueando para celulares na rede)")
            return True
        except PermissionError:
            print("[DnsServer] Erro: Privilégios de Administrador necessários para vincular à porta 53.")
            self.running = False
            return False
        except Exception as e:
            print(f"[DnsServer] Erro ao iniciar servidor DNS: {e}")
            self.running = False
            return False

    def stop(self):
        """Encerra o servidor DNS."""
        self.running = False
        if self.socket:
            try:
                self.socket.close()
            except Exception:
                pass
        print("[DnsServer] Servidor DNS parado.")

    def _server_loop(self):
        while self.running:
            try:
                data, client_addr = self.socket.recvfrom(2048)
                if not data:
                    continue

                # Processa a requisição DNS em uma thread separada para alta performance
                threading.Thread(target=self._handle_dns_query, args=(data, client_addr), daemon=True).start()
            except socket.error:
                break
            except Exception as e:
                if self.running:
                    print(f"[DnsServer] Exceção no loop DNS: {e}")

    def _handle_dns_query(self, data: bytes, client_addr):
        client_ip = client_addr[0]
        self.stats["total_queries"] += 1
        self.stats["active_clients"].add(client_ip)

        try:
            request = DNSRecord.parse(data)
            qname = str(request.q.qname).rstrip(".")
            qtype = request.q.qtype

            blocked = self.is_domain_blocked(qname)

            if blocked:
                self.stats["total_blocked"] += 1
                reply = DNSRecord(
                    DNSHeader(id=request.header.id, qr=1, aa=1, ra=1, rcode=RCODE.NOERROR),
                    q=request.q
                )
                if qtype == QTYPE.A:
                    reply.add_answer(RR(request.q.qname, QTYPE.A, rdata=A("0.0.0.0"), ttl=60))
                elif qtype == QTYPE.AAAA:
                    reply.add_answer(RR(request.q.qname, QTYPE.AAAA, rdata=AAAA("::"), ttl=60))

                response_data = reply.pack()
                self.socket.sendto(response_data, client_addr)

                if self.on_query_callback:
                    self.on_query_callback({
                        "client_ip": client_ip,
                        "domain": qname,
                        "blocked": True,
                        "timestamp": time.strftime("%H:%M:%S")
                    })
            else:
                # Encaminha para o Upstream DNS (Cloudflare / Google)
                response_data = self._forward_upstream(data)
                if response_data:
                    self.socket.sendto(response_data, client_addr)

                if self.on_query_callback:
                    self.on_query_callback({
                        "client_ip": client_ip,
                        "domain": qname,
                        "blocked": False,
                        "timestamp": time.strftime("%H:%M:%S")
                    })

        except Exception:
            pass

    def _forward_upstream(self, data: bytes) -> Optional[bytes]:
        """Encaminha consultas permitidas para servidores DNS públicos de alta velocidade."""
        for upstream_ip in UPSTREAM_DNS_SERVERS:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                sock.settimeout(1.5)
                sock.sendto(data, (upstream_ip, 53))
                resp, _ = sock.recvfrom(2048)
                sock.close()
                return resp
            except Exception:
                continue
        return None
