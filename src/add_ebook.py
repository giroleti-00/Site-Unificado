# -*- coding: utf-8 -*-
"""Adiciona ou atualiza e-books em src/ebooks.py a partir de um arquivo JSON.

Usado pela Central de Marketing Convivus (publicação automática), mas funciona à mão:
    python3 src/add_ebook.py ebook.json

O JSON é um objeto ou uma lista de objetos com:
    slug, titulo, subtitulo, pontos (lista de 2 a 6 frases), pdf (nome do arquivo já colocado em
    src/assets_src/ebooks/), e opcionalmente post_slug (artigo de origem), capa (imagem em
    src/assets_src/ebooks/) e date (AAAA-MM-DD; padrão: hoje).
Um slug que já existe é atualizado. Imprime os slugs gravados.
"""
import datetime, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, 'ebooks.py')
DIR = os.path.join(HERE, 'assets_src', 'ebooks')


def plain(t, n):
    t = re.sub(r'<[^>]+>', '', str(t or '')).strip()
    t = t.replace('"', '”').replace('<', '').replace('>', '').replace('&', 'e')
    return t[:n]


def load():
    ns = {}
    exec(open(FILE, encoding='utf-8').read(), ns)
    return ns.get('EBOOKS', [])


def check(e):
    slug = str(e.get('slug', ''))
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug) or len(slug) > 80:
        raise ValueError(f'slug inválido: {slug!r}')
    ps = e.get('post_slug') or ''
    if ps and not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', ps):
        raise ValueError(f'post_slug inválido: {ps!r}')
    pdf = str(e.get('pdf', ''))
    if not re.fullmatch(r'[a-z0-9][a-z0-9.-]*\.pdf', pdf) or not os.path.isfile(os.path.join(DIR, pdf)):
        raise ValueError(f'PDF não encontrado em src/assets_src/ebooks/: {pdf!r}')
    capa = str(e.get('capa') or '')
    if capa and (not re.fullmatch(r'[a-z0-9][a-z0-9.-]*\.(png|jpg)', capa) or not os.path.isfile(os.path.join(DIR, capa))):
        raise ValueError(f'capa não encontrada em src/assets_src/ebooks/: {capa!r}')
    titulo = plain(e.get('titulo'), 120)
    if len(titulo) < 5:
        raise ValueError('falta o título do e-book')
    pontos = [plain(p, 200) for p in (e.get('pontos') or []) if plain(p, 200)]
    if not 2 <= len(pontos) <= 6:
        raise ValueError('o e-book precisa de 2 a 6 pontos em "pontos"')
    date = str(e.get('date') or datetime.date.today().isoformat())
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date):
        raise ValueError(f'data inválida: {date!r}')
    out = {'slug': slug, 'post_slug': ps, 'titulo': titulo, 'subtitulo': plain(e.get('subtitulo'), 220),
           'pontos': pontos, 'pdf': pdf, 'date': date}
    if capa:
        out['capa'] = capa
    return out


def main(path):
    data = json.load(open(path, encoding='utf-8'))
    items = data if isinstance(data, list) else [data]
    cur = load()
    for raw in items:
        e = check(raw)
        cur = [x for x in cur if x.get('slug') != e['slug']] + [e]
        print(e['slug'])
    head = open(FILE, encoding='utf-8').read().split('EBOOKS =')[0]
    open(FILE, 'w', encoding='utf-8').write(head + 'EBOOKS = ' + json.dumps(cur, ensure_ascii=False, indent=1) + '\n')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('uso: python3 src/add_ebook.py ebook.json')
    try:
        main(sys.argv[1])
    except ValueError as err:
        sys.exit('erro: ' + str(err))
