import os
import sys
import json
import re
import time
import urllib.request
import urllib.error
from html import unescape
from pathlib import Path

BASE_URL = "https://cdc-arquitectos.com"
OUTPUT_DIR = Path("/Users/Diseno1/Desktop/test_site/dameclic3/backup_cdc_arquitectos")

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'Accept-Language': 'es-ES,es;q=0.9,en;q=0.8'
}

def fetch_url(url, is_json=False):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
            if is_json:
                return json.loads(data.decode('utf-8'))
            return data
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def fetch_text(url):
    data = fetch_url(url, is_json=False)
    if data:
        return data.decode('utf-8', errors='ignore')
    return None

def clean_html_to_markdown(html_content):
    if not html_content:
        return ""
    
    text = html_content
    # Remove script and style
    text = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', text, flags=re.DOTALL | re.I)
    
    # Visual composer shortcodes cleanup if any
    text = re.sub(r'\[/?vc_[^\]]*\]', '', text)
    
    # Headings
    for i in range(6, 0, -1):
        text = re.sub(rf'<h{i}[^>]*>(.*?)</h{i}>', rf'\n\n{"#" * i} \1\n\n', text, flags=re.DOTALL | re.I)
    
    # Blockquotes
    text = re.sub(r'<blockquote[^>]*>(.*?)</blockquote>', r'\n\n> \1\n\n', text, flags=re.DOTALL | re.I)
    
    # Paragraphs and breaks
    text = re.sub(r'<p[^>]*>(.*?)</p>', r'\n\n\1\n\n', text, flags=re.DOTALL | re.I)
    text = re.sub(r'<br\s*/?>', r'\n', text, flags=re.I)
    
    # Bold / Italic
    text = re.sub(r'<(strong|b)[^>]*>(.*?)</\1>', r'**\2**', text, flags=re.DOTALL | re.I)
    text = re.sub(r'<(em|i)[^>]*>(.*?)</\1>', r'*\2*', text, flags=re.DOTALL | re.I)
    
    # Links
    def link_repl(match):
        href = match.group(1)
        body = match.group(2).strip()
        return f"[{body}]({href})"
    text = re.sub(r'<a\s+[^>]*href=[\"\']([^\"\']+)[\"\'][^>]*>(.*?)</a>', link_repl, text, flags=re.DOTALL | re.I)
    
    # Images
    def img_repl(match):
        attrs = match.group(1)
        src_m = re.search(r'src=[\"\']([^\"\']+)[\"\']', attrs, re.I)
        alt_m = re.search(r'alt=[\"\']([^\"\']*)[\"\']', attrs, re.I)
        src = src_m.group(1) if src_m else ''
        alt = alt_m.group(1) if alt_m else ''
        return f"\n\n![{alt}]({src})\n\n"
    text = re.sub(r'<img\s+([^>]+)>', img_repl, text, flags=re.I)
    
    # Lists
    text = re.sub(r'<li[^>]*>(.*?)</li>', r'\n- \1', text, flags=re.DOTALL | re.I)
    text = re.sub(r'</?[ou]l[^>]*>', r'\n', text, flags=re.I)
    
    # Strip remaining tags
    text = re.sub(r'<[^>]+>', ' ', text)
    
    # Unescape HTML entities
    text = unescape(text)
    
    # Clean whitespace
    lines = [line.strip() for line in text.splitlines()]
    cleaned_lines = []
    blank = False
    for line in lines:
        if line:
            cleaned_lines.append(line)
            blank = False
        elif not blank:
            cleaned_lines.append("")
            blank = True
            
    return "\n".join(cleaned_lines).strip()

def main():
    print("=== INICIANDO RESPALDO COMPLETO DE CDC-ARQUITECTOS.COM ===")
    
    # 1. Crear estructura de carpetas
    dirs = [
        OUTPUT_DIR / "data",
        OUTPUT_DIR / "data" / "sitemaps",
        OUTPUT_DIR / "raw_html" / "pages",
        OUTPUT_DIR / "raw_html" / "portfolio",
        OUTPUT_DIR / "raw_html" / "posts",
        OUTPUT_DIR / "content" / "pages",
        OUTPUT_DIR / "content" / "portfolio",
        OUTPUT_DIR / "content" / "blog",
        OUTPUT_DIR / "assets" / "images"
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    
    # 2. Descargar Sitemaps
    print("\n--- 1. Descargando Sitemaps ---")
    sitemaps = [
        "sitemap_index.xml",
        "page-sitemap.xml",
        "post-sitemap.xml",
        "portfolio-sitemap.xml",
        "category-sitemap.xml",
        "project-type-sitemap.xml"
    ]
    for sm in sitemaps:
        sm_url = f"{BASE_URL}/{sm}"
        xml_text = fetch_text(sm_url)
        if xml_text:
            (OUTPUT_DIR / "data" / "sitemaps" / sm).write_text(xml_text, encoding="utf-8")
            print(f"  Guardado sitemap: {sm}")

    # 3. Descargar datos de WordPress REST API
    print("\n--- 2. Descargando datos de WordPress REST API ---")
    
    site_info = fetch_url(f"{BASE_URL}/wp-json/", is_json=True)
    if site_info:
        (OUTPUT_DIR / "data" / "site_info.json").write_text(json.dumps(site_info, indent=2, ensure_ascii=False), encoding="utf-8")
        print("  Guardado: site_info.json")

    pages = fetch_url(f"{BASE_URL}/wp-json/wp/v2/pages?per_page=100", is_json=True) or []
    (OUTPUT_DIR / "data" / "pages.json").write_text(json.dumps(pages, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Guardado: pages.json ({len(pages)} páginas)")

    posts = fetch_url(f"{BASE_URL}/wp-json/wp/v2/posts?per_page=100", is_json=True) or []
    (OUTPUT_DIR / "data" / "posts.json").write_text(json.dumps(posts, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Guardado: posts.json ({len(posts)} entradas de blog)")

    categories = fetch_url(f"{BASE_URL}/wp-json/wp/v2/categories?per_page=100", is_json=True) or []
    (OUTPUT_DIR / "data" / "categories.json").write_text(json.dumps(categories, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Guardado: categories.json ({len(categories)} categorías)")

    tags = fetch_url(f"{BASE_URL}/wp-json/wp/v2/tags?per_page=100", is_json=True) or []
    (OUTPUT_DIR / "data" / "tags.json").write_text(json.dumps(tags, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Guardado: tags.json ({len(tags)} etiquetas)")

    # Media items (1 y 2 página)
    media_all = []
    for page_num in [1, 2]:
        m_data = fetch_url(f"{BASE_URL}/wp-json/wp/v2/media?per_page=100&page={page_num}", is_json=True)
        if m_data:
            media_all.extend(m_data)
    (OUTPUT_DIR / "data" / "media.json").write_text(json.dumps(media_all, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Guardado: media.json ({len(media_all)} archivos multimedia)")

    # 4. Descargar HTML de Páginas Principales
    print("\n--- 3. Descargando HTML y generando Markdown de Páginas Principales ---")
    page_urls = {
        "inicio": f"{BASE_URL}/",
        "quienes-somos": f"{BASE_URL}/quienes-somos/",
        "servicios": f"{BASE_URL}/servicios/",
        "blog": f"{BASE_URL}/blog/"
    }
    for slug, url in page_urls.items():
        html = fetch_text(url)
        if html:
            (OUTPUT_DIR / "raw_html" / "pages" / f"{slug}.html").write_text(html, encoding="utf-8")
            print(f"  HTML descargado: {slug}.html")
            
            # Find page from API
            page_obj = next((p for p in pages if p.get('slug') == slug or (slug == 'inicio' and p.get('slug') in ['inicio', 'home', ''])), None)
            raw_content = page_obj['content']['rendered'] if page_obj else html
            title_text = page_obj['title']['rendered'] if page_obj else slug.replace('-', ' ').title()
            
            md_content = f"# {unescape(title_text)}\n\nURL Original: {url}\n\n"
            md_content += clean_html_to_markdown(raw_content)
            (OUTPUT_DIR / "content" / "pages" / f"{slug}.md").write_text(md_content, encoding="utf-8")
            print(f"  Markdown generado: content/pages/{slug}.md")

    # 5. Descargar HTML y procesar Portafolio
    print("\n--- 4. Descargando y procesando Portafolio (Proyectos) ---")
    portfolio_slugs = [
        'externo-1', 'externo-2', 'interno-1', 'interno-2',
        'interno-3', 'interno-4', 'maqueta-1', 'maqueta-2'
    ]
    portfolio_data = []
    for slug in portfolio_slugs:
        url = f"{BASE_URL}/portfolio/{slug}/"
        html = fetch_text(url)
        if html:
            (OUTPUT_DIR / "raw_html" / "portfolio" / f"{slug}.html").write_text(html, encoding="utf-8")
            
            # Extract title
            title_m = re.search(r'<title>(.*?)</title>', html, re.I)
            title = unescape(title_m.group(1).split('-')[0].strip()) if title_m else slug
            
            # Extract images in portfolio item
            imgs = re.findall(r'https://cdc-arquitectos\.com/wp-content/uploads/[^\"\'\s]+\.(?:jpg|jpeg|png|webp)', html, re.I)
            unique_imgs = [img for img in dict.fromkeys(imgs) if 'favicon' not in img and 'logo' not in img]
            
            # Categories
            cats = re.findall(r'rel=[\"\']tag[\"\'][^>]*>(.*?)</a>', html, re.I)
            
            item_info = {
                "slug": slug,
                "title": title,
                "url": url,
                "categories": cats,
                "images": unique_imgs
            }
            portfolio_data.append(item_info)
            
            # Markdown
            md = f"---\ntitle: \"{title}\"\nslug: \"{slug}\"\nurl: \"{url}\"\ncategories: {json.dumps(cats, ensure_ascii=False)}\nimages:\n"
            for im in unique_imgs:
                md += f"  - \"{im}\"\n"
            md += f"---\n\n# {title}\n\n**Categoría:** {', '.join(cats) if cats else 'Portafolio'}\n\n"
            md += f"**URL Original:** [{url}]({url})\n\n"
            md += "## Galería de Renders\n\n"
            for im in unique_imgs:
                md += f"![{title}]({im})\n\n"
            
            (OUTPUT_DIR / "content" / "portfolio" / f"{slug}.md").write_text(md, encoding="utf-8")
            print(f"  Portafolio procesado: {slug}")

    (OUTPUT_DIR / "data" / "portfolio.json").write_text(json.dumps(portfolio_data, indent=2, ensure_ascii=False), encoding="utf-8")

    # 6. Descargar HTML y procesar Posts de Blog
    print("\n--- 5. Descargando y procesando Entradas de Blog ---")
    cat_dict = {c['id']: c['name'] for c in categories}
    tag_dict = {t['id']: t['name'] for t in tags}
    
    for post in posts:
        slug = post['slug']
        url = post['link']
        title = unescape(post['title']['rendered'])
        date = post['date']
        raw_content = post['content']['rendered']
        excerpt = clean_html_to_markdown(post['excerpt']['rendered'])
        
        post_cats = [cat_dict.get(cid, str(cid)) for cid in post.get('categories', [])]
        post_tags = [tag_dict.get(tid, str(tid)) for tid in post.get('tags', [])]
        
        # Featured media URL
        feat_img_id = post.get('featured_media')
        feat_img_obj = next((m for m in media_all if m['id'] == feat_img_id), None)
        feat_img_url = feat_img_obj.get('source_url', '') if feat_img_obj else ''
        
        # Download raw HTML
        html = fetch_text(url)
        if html:
            (OUTPUT_DIR / "raw_html" / "posts" / f"{slug}.html").write_text(html, encoding="utf-8")
        
        # Markdown
        clean_body = clean_html_to_markdown(raw_content)
        safe_excerpt = excerpt.replace('"', '\\"')
        
        md = f"""---
title: "{title}"
slug: "{slug}"
date: "{date}"
url: "{url}"
featured_image: "{feat_img_url}"
categories: {json.dumps(post_cats, ensure_ascii=False)}
tags: {json.dumps(post_tags, ensure_ascii=False)}
excerpt: "{safe_excerpt}"
---

# {title}

**Fecha de publicación:** {date[:10]}  
**Categoría:** {', '.join(post_cats)}  
**Etiquetas:** {', '.join(post_tags)}  
**URL Original:** [{url}]({url})  

"""
        if feat_img_url:
            md += f"![{title}]({feat_img_url})\n\n"
            
        md += clean_body
        
        (OUTPUT_DIR / "content" / "blog" / f"{slug}.md").write_text(md, encoding="utf-8")
        print(f"  Post procesado: {slug}")

    # 7. Descargar imágenes y activos
    print(f"\n--- 6. Descargando activos multimedia ({len(media_all)} elementos) ---")
    images_index = []
    
    # Recolectar URLs únicas de media.json y las encontradas en posts/páginas
    unique_image_urls = set()
    for m in media_all:
        src = m.get('source_url')
        if src:
            unique_image_urls.add(src)
            
    # Also add portfolio images
    for p in portfolio_data:
        for im in p['images']:
            unique_image_urls.add(im)
            
    print(f"  Total de URLs únicas de imágenes a descargar: {len(unique_image_urls)}")
    
    downloaded_count = 0
    skipped_count = 0
    error_count = 0
    
    for idx, img_url in enumerate(sorted(unique_image_urls), 1):
        filename = img_url.split('/')[-1].split('?')[0]
        # Clean filename
        clean_name = re.sub(r'[^a-zA-Z0-9_\.-]', '_', filename)
        dest_path = OUTPUT_DIR / "assets" / "images" / clean_name
        
        # Buscar metadata en media_all si existe
        m_info = next((m for m in media_all if m.get('source_url') == img_url), None)
        alt_text = m_info.get('alt_text', '') if m_info else ''
        media_title = m_info.get('title', {}).get('rendered', '') if m_info else clean_name
        mime_type = m_info.get('mime_type', '') if m_info else ''
        details = m_info.get('media_details', {}) if m_info else {}
        width = details.get('width', 0)
        height = details.get('height', 0)
        
        images_index.append({
            "original_url": img_url,
            "local_file": f"assets/images/{clean_name}",
            "filename": clean_name,
            "title": media_title,
            "alt_text": alt_text,
            "mime_type": mime_type,
            "width": width,
            "height": height
        })
        
        if dest_path.exists() and dest_path.stat().st_size > 0:
            skipped_count += 1
            continue
            
        img_bytes = fetch_url(img_url)
        if img_bytes:
            dest_path.write_bytes(img_bytes)
            downloaded_count += 1
            if downloaded_count % 10 == 0 or downloaded_count == len(unique_image_urls):
                print(f"    Descargadas {downloaded_count}/{len(unique_image_urls)} imágenes...")
        else:
            error_count += 1
            print(f"    [Error] No se pudo descargar: {img_url}")
            
    (OUTPUT_DIR / "assets" / "images_index.json").write_text(json.dumps(images_index, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  Descarga finalizada: {downloaded_count} descargadas, {skipped_count} ya existían, {error_count} errores.")
    print("  Índice de imágenes guardado en assets/images_index.json")

    print("\n=== RESPALDO COMPLETADO CON ÉXITO ===")

if __name__ == "__main__":
    main()
