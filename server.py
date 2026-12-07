"""Servidor local do Stremio leve.

Faz duas coisas:
1. Entrega o arquivo stremio-ipad.html para o iPad.
2. Repassa as requisições HTTPS (catálogo, addons, conta Stremio e imagens),
   porque o Safari do iOS 9 não consegue fazê-las sozinho.

Uso: python server.py   (precisa do Python 3.7 ou mais novo)
Use só na sua rede doméstica: qualquer aparelho no seu Wi-Fi consegue usar o repasse.
"""
import gzip
import os
import re
import socket
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.error import HTTPError
from urllib.parse import urlparse, urlsplit, urlunsplit, parse_qs, quote, urljoin
from urllib.request import Request, urlopen

PORT = 8000
HERE = os.path.dirname(os.path.abspath(__file__))


CACHE = {}  # guarda imagens ja baixadas (ate 400) para carregar mais rapido
RESOLVED = {}  # link do video -> endereco final depois dos redirecionamentos


def fix_url(url):
    """Codifica espacos e acentos no endereco, sem codificar duas vezes."""
    parts = urlsplit(url)
    path = quote(parts.path, safe="/%:@!$&'()*+,;=~-._")
    query = quote(parts.query, safe="/%:@!$&'()*+,;=?~-._")
    return urlunsplit((parts.scheme, parts.netloc, path, query, ''))


TIME_RE = re.compile(r'(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})')


def shift_time(match, delta):
    secs = (int(match.group(1) or 0) * 3600 + int(match.group(2)) * 60
            + int(match.group(3)) + int(match.group(4)) / 1000.0 + delta)
    ms = int(round(max(0.0, secs) * 1000))
    return '%02d:%02d:%02d.%03d' % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def to_vtt(text, shift=0.0):
    """Converte SRT (ou VTT) para VTT, corrige virgulas, tira marcacoes ASS e aplica o atraso."""
    text = text.lstrip('\ufeff').replace('\r\n', '\n').replace('\r', '\n')
    text = re.sub(r'\{\\[^}]*\}', '', text)
    if not text.lstrip().startswith('WEBVTT'):
        text = 'WEBVTT\n\n' + text
    lines = []
    for line in text.split('\n'):
        if '-->' in line:
            line = TIME_RE.sub(lambda m: shift_time(m, shift), line)
        lines.append(line)
    return '\n'.join(lines)


def sniff(chunk):
    """Descobre o formato do arquivo olhando os primeiros bytes."""
    if chunk[4:8] == b'ftyp':
        if b'hvc1' in chunk or b'hev1' in chunk:
            return 'MP4 com HEVC (o iOS 9 nao toca)'
        if b'avc1' in chunk:
            return 'MP4 com H.264 (o iOS 9 toca)'
        return 'MP4/MOV'
    if chunk[:4] == b'\x1a\x45\xdf\xa3':
        return 'MKV/WebM (o iOS 9 nao toca)'
    if chunk[:7] == b'#EXTM3U':
        return 'HLS'
    if chunk[:4] == b'RIFF':
        return 'AVI (o iOS 9 nao toca)'
    if chunk.lstrip()[:1] == b'<' or chunk[:1] == b'{':
        return 'TEXTO/HTML/JSON, nao e video: %r' % chunk[:80]
    return 'desconhecido'


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def _proxy(self, method):
        query = parse_qs(urlparse(self.path).query)
        target = (query.get('u') or [''])[0]
        if not target.startswith(('http://', 'https://')):
            self.send_error(400, 'Endereco invalido')
            return

        headers = {'User-Agent': 'Mozilla/5.0 (StremioLite)'}
        body = None
        if method == 'POST':
            size = int(self.headers.get('Content-Length') or 0)
            body = self.rfile.read(size)
            headers['Content-Type'] = self.headers.get('Content-Type', 'application/json')

        target = fix_url(target)
        if method == 'GET' and target in CACHE:
            status, ctype, data = CACHE[target]
        else:
            req = Request(target, data=body, method=method, headers=headers)
            try:
                with urlopen(req, timeout=25) as resp:
                    data = resp.read()
                    status = resp.status
                    ctype = resp.headers.get('Content-Type', 'application/octet-stream')
            except HTTPError as err:
                data = err.read()
                status = err.code
                ctype = err.headers.get('Content-Type', 'text/plain')
            except Exception as err:
                print('[repasse] ERRO %s -> %s' % (urlparse(target).netloc, err))
                self.send_error(502, 'Falha ao acessar o endereco')
                return
            if status >= 400:
                print('[repasse] HTTP %s em %s%s' % (status, urlparse(target).netloc, urlparse(target).path[:60]))
            elif method == 'GET' and ctype.startswith('image/') and len(CACHE) < 400:
                CACHE[target] = (status, ctype, data)

        self.send_response(status)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _video(self):
        query = parse_qs(urlparse(self.path).query)
        target = (query.get('u') or [''])[0]
        if not target.startswith(('http://', 'https://')):
            self.send_error(400, 'Endereco invalido')
            return
        target = fix_url(target)

        headers = {'User-Agent': 'Mozilla/5.0 (StremioLite)'}
        rng = self.headers.get('Range')
        if rng:
            headers['Range'] = rng
        source = RESOLVED.get(target, target)
        resp = None
        for attempt in (0, 1):
            try:
                resp = urlopen(Request(source, headers=headers), timeout=30)
            except HTTPError as err:
                resp = err
            except Exception as err:
                print('[video] ERRO ao acessar %s: %s' % (urlparse(target).netloc, err))
                self.send_error(502, 'Falha ao acessar o video')
                return
            code = getattr(resp, 'status', None) or resp.code
            if code >= 400 and source != target and attempt == 0:
                print('[video] endereco guardado falhou (HTTP %s); tentando o link original' % code)
                RESOLVED.pop(target, None)
                resp.close()
                source = target
                continue
            break
        code = getattr(resp, 'status', None) or resp.code
        if code < 400 and resp.geturl() != target and target not in RESOLVED:
            if len(RESOLVED) > 200:
                RESOLVED.clear()
            RESOLVED[target] = resp.geturl()
            print('[video] redirecionado para %s (guardado para os proximos pedidos)' % urlparse(resp.geturl()).netloc)

        status = getattr(resp, 'status', None) or resp.code
        ctype = resp.headers.get('Content-Type', '') or ''
        length = resp.headers.get('Content-Length')
        final_url = resp.geturl()
        print('[video] %s -> HTTP %s | tipo=%s | tamanho=%s | pedido=%s' % (
            urlparse(final_url).netloc, status, ctype or '?', length or '?', rng or '-'))
        is_playlist = 'mpegurl' in ctype.lower() or urlparse(final_url).path.endswith('.m3u8')

        try:
            if status >= 400:
                data = resp.read(4000)
                print('[video] resposta de erro: %r' % data[:200])
                self.send_response(status)
                self.send_header('Content-Type', ctype or 'text/plain')
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

            if is_playlist:
                text = resp.read().decode('utf-8', 'replace')
                data = rewrite_playlist(text, final_url).encode('utf-8')
                self.send_response(status)
                self.send_header('Content-Type', 'application/vnd.apple.mpegurl')
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

            if not ctype or 'octet-stream' in ctype.lower():
                ctype = 'video/mp4'

            # Se o servidor de origem ignorou o pedido de trecho (Range) que comeca em 0,
            # responde como 206 so com o trecho pedido, que e o que o Safari exige.
            match = re.match(r'bytes=(\d+)-(\d*)$', rng or '')
            limit = None
            if (status == 200 and match and match.group(1) == '0' and length and length.isdigit()
                    and not resp.headers.get('Content-Range')):
                total = int(length)
                end = min(int(match.group(2)) if match.group(2) else total - 1, total - 1)
                limit = end + 1
                print('[video] origem ignorou Range; respondendo 206 de 0 a %d' % end)
                self.send_response(206)
                self.send_header('Content-Range', 'bytes 0-%d/%d' % (end, total))
                self.send_header('Content-Length', str(limit))
                self.send_header('Accept-Ranges', 'bytes')
            else:
                self.send_response(status)
                for name in ('Content-Length', 'Content-Range', 'Accept-Ranges'):
                    value = resp.headers.get(name)
                    if value:
                        self.send_header(name, value)
            self.send_header('Content-Type', ctype)
            self.end_headers()

            first = True
            sent = 0
            while True:
                size = 64 * 1024 if limit is None else min(64 * 1024, limit - sent)
                if size <= 0:
                    break
                chunk = resp.read(size)
                if not chunk:
                    break
                if first:
                    first = False
                    starts_at_zero = (not rng) or rng.startswith('bytes=0-')
                    if starts_at_zero and len(chunk) >= 12:
                        print('[video] formato detectado: %s' % sniff(chunk))
                self.wfile.write(chunk)
                sent += len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass  # o iPad fechou a conexao (normal ao pular no video)
        finally:
            resp.close()

    def _subtitle(self):
        query = parse_qs(urlparse(self.path).query)
        target = (query.get('u') or [''])[0]
        if not target.startswith(('http://', 'https://')):
            self.send_error(400, 'Endereco invalido')
            return
        try:
            shift = float((query.get('shift') or ['0'])[0])
        except ValueError:
            shift = 0.0
        req = Request(fix_url(target), headers={'User-Agent': 'Mozilla/5.0 (StremioLite)'})
        try:
            with urlopen(req, timeout=25) as resp:
                raw = resp.read(5 * 1024 * 1024)
        except HTTPError as err:
            print('[legenda] HTTP %s em %s' % (err.code, urlparse(target).netloc))
            self.send_error(err.code, 'Legenda indisponivel')
            return
        except Exception as err:
            print('[legenda] ERRO %s: %s' % (urlparse(target).netloc, err))
            self.send_error(502, 'Falha ao acessar a legenda')
            return
        if raw[:2] == b'\x1f\x8b':
            try:
                raw = gzip.decompress(raw)
            except Exception:
                pass
        try:
            text = raw.decode('utf-8-sig')
        except UnicodeDecodeError:
            text = raw.decode('cp1252', 'replace')  # legendas antigas em portugues costumam ser assim
        data = to_vtt(text, shift).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/vtt; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.startswith('/s?'):
            self._subtitle()
            return
        if self.path.startswith('/v?'):
            self._video()
            return
        if self.path.startswith('/p?'):
            self._proxy('GET')
            return
        if self.path == '/':
            self.path = '/stremio-ipad.html'
        super().do_GET()

    def do_POST(self):
        if self.path.startswith('/p?'):
            self._proxy('POST')
            return
        self.send_error(405)


def rewrite_playlist(text, base):
    """Faz os links de dentro de uma playlist HLS (.m3u8) passarem pelo repasse."""
    def wrap(link):
        return '/v?u=' + quote(urljoin(base, link), safe='')

    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            lines.append(line)
        elif stripped.startswith('#'):
            lines.append(re.sub(r'URI="([^"]+)"', lambda m: 'URI="%s"' % wrap(m.group(1)), line))
        else:
            lines.append(wrap(stripped))
    return '\n'.join(lines)


def local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return 'IP-DO-PC'


if __name__ == '__main__':
    print('No iPad, abra: http://%s:%d' % (local_ip(), PORT))
    print('Para parar, aperte Ctrl+C.')
    ThreadingHTTPServer(('0.0.0.0', PORT), Handler).serve_forever()
