#!/usr/bin/env python3
"""
R.M Imobiliária - Servidor web da interface de orçamento.
Usa apenas a biblioteca padrão do Python.
"""

from __future__ import annotations

import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

from models import Apartamento, Casa, Cliente, Estudio, Orcamento

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"
HOST = "127.0.0.1"
PORT = 8000


def montar_orcamento(dados: dict) -> Orcamento:
    nome = str(dados.get("nome", "")).strip() or "Cliente"
    possui_criancas = bool(dados.get("possui_criancas", False))
    tipo = str(dados.get("tipo", "")).lower()
    parcelas = int(dados.get("parcelas_contrato", 1))
    cliente = Cliente(nome=nome, possui_criancas=possui_criancas)

    if tipo == "apartamento":
        imovel = Apartamento(
            quartos=int(dados.get("quartos", 1)),
            possui_garagem=bool(dados.get("possui_garagem", False)),
            possui_criancas=possui_criancas,
        )
    elif tipo == "casa":
        imovel = Casa(
            quartos=int(dados.get("quartos", 1)),
            possui_garagem=bool(dados.get("possui_garagem", False)),
        )
    elif tipo in {"estudio", "estúdio"}:
        imovel = Estudio(vagas_estacionamento=int(dados.get("vagas_estacionamento", 0)))
    else:
        raise ValueError("Tipo de imóvel inválido. Use apartamento, casa ou estudio.")

    return Orcamento(cliente=cliente, imovel=imovel, parcelas_contrato=parcelas)


class Handler(BaseHTTPRequestHandler):
    server_version = "RMImobiliaria/1.0"

    def log_message(self, fmt: str, *args) -> None:
        print(f"[R.M] {self.address_string()} - {fmt % args}")

    def do_GET(self) -> None:
        path = unquote(self.path.split("?", 1)[0])
        if path in {"/", "/index.html"}:
            self._enviar_arquivo(STATIC / "index.html")
            return
        if path.startswith("/static/"):
            arquivo = STATIC / path.removeprefix("/static/")
            if arquivo.resolve().is_relative_to(STATIC.resolve()) and arquivo.is_file():
                self._enviar_arquivo(arquivo)
                return
        self._json({"erro": "Página não encontrada."}, status=404)

    def do_POST(self) -> None:
        path = unquote(self.path.split("?", 1)[0])
        try:
            dados = self._ler_json()
        except (json.JSONDecodeError, UnicodeDecodeError):
            self._json({"erro": "JSON inválido."}, status=400)
            return

        try:
            if path == "/api/orcamento":
                orcamento = montar_orcamento(dados)
                self._json(orcamento.to_dict())
                return
            if path == "/api/csv":
                orcamento = montar_orcamento(dados)
                caminho = orcamento.gerar_csv()
                nome = caminho.name
                conteudo = orcamento.gerar_csv_texto().encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/csv; charset=utf-8")
                self.send_header(
                    "Content-Disposition", f'attachment; filename="{nome}"'
                )
                self.send_header("Content-Length", str(len(conteudo)))
                self.end_headers()
                self.wfile.write(conteudo)
                return
        except (ValueError, TypeError, KeyError) as exc:
            self._json({"erro": str(exc)}, status=400)
            return

        self._json({"erro": "Endpoint não encontrado."}, status=404)

    def _ler_json(self) -> dict:
        tamanho = int(self.headers.get("Content-Length", 0))
        bruto = self.rfile.read(tamanho) if tamanho else b"{}"
        return json.loads(bruto.decode("utf-8") or "{}")

    def _json(self, payload: dict, status: int = 200) -> None:
        corpo = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _enviar_arquivo(self, caminho: Path) -> None:
        if not caminho.is_file():
            self._json({"erro": "Arquivo não encontrado."}, status=404)
            return
        tipo, _ = mimetypes.guess_type(str(caminho))
        dados = caminho.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", tipo or "application/octet-stream")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)


def main() -> None:
    servidor = ThreadingHTTPServer((HOST, PORT), Handler)
    print("=" * 52)
    print("  R.M IMOBILIÁRIA — Interface Web")
    print(f"  Abra: http://{HOST}:{PORT}")
    print("  Pressione Ctrl+C para encerrar")
    print("=" * 52)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        servidor.server_close()


if __name__ == "__main__":
    main()
