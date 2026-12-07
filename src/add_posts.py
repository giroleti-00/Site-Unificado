# -*- coding: utf-8 -*-
"""Adiciona artigos novos ao src/blog_posts.py a partir de um arquivo JSON.

Usado pelo Estúdio do Blog Convivus (publicação automática), mas funciona à mão:
    python3 src/add_posts.py novos.json

O JSON é uma lista de artigos com os mesmos campos de POSTS:
    slug, title, desc, date (AAAA-MM-DD), cat, icon, read, body (HTML) e,
    opcionalmente, faq (lista de [pergunta, resposta]) e a foto de capa:
    image e image_og (nomes de arquivos já colocados em src/assets_src) e image_alt.

A data de cada artigo vira o dia em que ele entra no site (se a data pedida já
passou) e o horário fica em published_at, para o artigo novo aparecer sempre
primeiro, à esquerda, na listagem do blog.

Artigos cujo slug já existe são ignorados, então rodar duas vezes não duplica nada.
Imprime os slugs adicionados, um por linha.
"""
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POSTS_FILE = os.path.join(HERE, 'blog_posts.py')
REQ = ('slug', 'title', 'desc', 'date', 'cat', 'icon', 'read', 'body')
ALLOWED_TAGS = {'h2', 'h3', 'p', 'ul', 'ol', 'li', 'strong', 'em', 'a', 'br'}


def existing_slugs():
    src = open(POSTS_FILE, encoding='utf-8').read()
    return set(re.findall(r'"slug"\s*:\s*"([^"]+)"', src)), src


def plain(text):
    # título e resumo entram em atributos HTML e JSON-LD sem escape no gerador
    text = re.sub(r'<[^>]+>', '', str(text)).strip()
    text = re.sub(r'"([^"]*)"', '“\\1”', text)
    return text.replace('"', '”').replace('<', '').replace('>', '')


def check_body(body):
    tags = {t.lower() for t in re.findall(r'</?\s*([a-zA-Z0-9]+)', body)}
    bad = tags - ALLOWED_TAGS
    if bad:
        raise ValueError('tags HTML não permitidas no corpo: ' + ', '.join(sorted(bad)))
    if re.search(r'\son\w+\s*=|javascript:', body, re.I):
        raise ValueError('o corpo tem atributo de script ou link javascript:')


def to_block(p):
    for k in REQ:
        if k not in p or p[k] in (None, ''):
            raise ValueError(f'artigo {p.get("slug", "?")}: falta o campo {k}')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', p['slug']):
        raise ValueError(f'slug inválido: {p["slug"]}')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', p['date']):
        raise ValueError(f'data inválida em {p["slug"]}: {p["date"]}')
    if not re.fullmatch(r'[a-z0-9-]+', p['icon']):
        raise ValueError(f'ícone inválido em {p["slug"]}: {p["icon"]}')
    check_body(p['body'])
    for k in ('image', 'image_og'):
        if p.get(k):
            if not re.fullmatch(r'[a-z0-9-]+\.(jpg|png|webp)', p[k]):
                raise ValueError(f'nome de imagem inválido em {p["slug"]}: {p[k]}')
            if not os.path.isfile(os.path.join(HERE, 'assets_src', p[k])):
                raise ValueError(f'imagem não encontrada em src/assets_src: {p[k]}')
    if p.get('image_og') and not p.get('image'):
        raise ValueError(f'{p["slug"]}: image_og sem image')
    j = lambda v: json.dumps(v, ensure_ascii=False)
    lines = [
        '    {',
        f'        "slug": {j(p["slug"])},',
        f'        "title": {j(plain(p["title"]))},',
        f'        "desc": {j(plain(p["desc"]))},',
        f'        "date": {j(p["date"])},',
        f'        "published_at": {j(p["published_at"])},',
        f'        "cat": {j(plain(p["cat"]))},',
        f'        "icon": {j(p["icon"])},',
        f'        "read": {int(p["read"])},',
        f'        "body": {j(p["body"].strip())},',
    ]
    if p.get('image'):
        lines.append(f'        "image": {j(p["image"])},')
        if p.get('image_og'):
            lines.append(f'        "image_og": {j(p["image_og"])},')
        lines.append(f'        "image_alt": {j(plain(p.get("image_alt") or ""))},')
    faq = [x for x in (p.get('faq') or []) if len(x) == 2 and x[0] and x[1]]
    if faq:
        lines.append('        "faq": [')
        for q, a in faq:
            lines.append(f'            ({j(plain(q))},')
            lines.append(f'             {j(plain(a))}),')
        lines.append('        ],')
    lines.append('    },')
    return '\n'.join(lines)


def main(path):
    posts = json.load(open(path, encoding='utf-8'))
    slugs, src = existing_slugs()
    novos = [p for p in posts if p.get('slug') not in slugs]
    if not novos:
        return []
    agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    hoje = agora.strftime('%Y-%m-%d')
    for i, p in enumerate(novos):
        if not p.get('date') or p['date'] < hoje:
            p['date'] = hoje
        # segundos distintos para manter a ordem do lote
        p['published_at'] = (agora + datetime.timedelta(seconds=i)).strftime('%Y-%m-%dT%H:%M:%S-03:00')
    blocks = '\n'.join(to_block(p) for p in novos)
    idx = src.rstrip().rfind(']')
    if idx < 0:
        raise SystemExit('não achei o fim da lista POSTS')
    new_src = src[:idx].rstrip() + '\n' + blocks + '\n]\n'
    compile(new_src, POSTS_FILE, 'exec')  # falha antes de gravar se algo quebrar
    open(POSTS_FILE, 'w', encoding='utf-8').write(new_src)
    return [p['slug'] for p in novos]


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('uso: python3 src/add_posts.py arquivo.json')
    for s in main(sys.argv[1]):
        print(s)
