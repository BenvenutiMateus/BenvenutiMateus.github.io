"""Build the static English and Portuguese pages using only Python's standard library."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'content/site.json').read_text())
PROFILE = DATA['profile']
NAME = PROFILE['name']


def icon(kind):
    paths = {
        'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
        'theme': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
        'github': '<path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z" fill="currentColor"/>',
        'linkedin': '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
        'instagram': '<rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>',
    }
    return f'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths.get(kind, "")}</svg>'


def link(url, label, cls='', extra=''):
    return f'<a href="{escape(url, quote=True)}"'+(f' class="{cls}"' if cls else '')+f' {extra}>{escape(label)}</a>'


def link_with_icon(url, label, icon_kind, cls='', extra=''):
    ic = icon(icon_kind) if icon_kind in paths_global else ''
    return f'<a href="{escape(url, quote=True)}"'+(f' class="{cls}"' if cls else '')+f' {extra}>{ic} <span>{escape(label)}</span></a>'


paths_global = {
    'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
    'theme': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
    'github': '<path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z" fill="currentColor"/>',
    'linkedin': '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
    'instagram': '<rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>',
}


def paragraphs(items):
    return ''.join(f'<p>{p}</p>' for p in items)


def tags(items):
    return '<ul class="tag-list">'+''.join(f'<li>{escape(x)}</li>' for x in items)+'</ul>'


def contacts(ui, prefix, include_email=False):
    items = []
    if include_email:
        items.append(link('mailto:'+PROFILE['email'], ui['contact']['email'], 'social-button'))
    for key, label in [('github','GitHub'), ('linkedin','LinkedIn'), ('instagram','Instagram'), ('lattes','Lattes'), ('orcid','ORCID')]:
        if PROFILE.get(key):
            extra = 'target="_blank" rel="noopener noreferrer"' if PROFILE[key].startswith('http') else ''
            items.append(link_with_icon(PROFILE[key], label, key, 'social-button', extra))
    return '<div class="social-links">'+''.join(items)+'</div>'


def cv_links(ui, prefix, lang):
    url = prefix+PROFILE['cv'][lang]
    return '<div class="social-links">'+link(url,ui['view_cv'],'social-button')+link(url,ui['download'],'social-button', 'download="Mateus-Benvenuti-CV.pdf"')+'</div>'+f'<p class="detail cv-note">{ui["cv_note"]}</p>'


def card(project, lang, prefix, featured=False):
    ui=DATA[lang];p=project[lang];pid=project['id']
    image=f'<img src="{prefix}assets/projects/{project["image"]}" alt="{ui["preview"]}: {escape(p["title"])}" width="600" height="240" loading="lazy">'
    title=link('projects.html#'+pid,p['title']) if featured else escape(p['title'])
    detail='' if featured else '<details><summary>'+ui['details']+'</summary><ul>'+''.join(f'<li>{escape(x)}</li>' for x in p['details'])+'</ul></details>'
    href='projects.html#'+pid if featured else project['url']
    actions=link(href,ui['view_project'],'work-link')+link(PROFILE['github']+'/'+project['repo'],'GitHub','work-link', 'target="_blank" rel="noopener noreferrer"')
    id_attr = ' id="' + pid + '"' if not featured else ''
    type_map={'promotions':'automation','graph-learning':'research','marketplace-analysis':'analysis','personal':'dashboard'}
    type_attr=type_map.get(project['id'],'analysis')
    return f'<article class="work-card" data-project-type="{type_attr}"{id_attr}>{image}<div class="work-copy"><p class="detail">{p["category"]}</p><h2>{title}</h2><p>{p["summary"]}</p>{tags(project["tech"])}{detail}<div class="work-actions">{actions}</div></div></article>'


def body(page,lang,prefix):
    u=DATA[lang]
    if page=='index':
        h=u['home']
        actions='<div class="social-links">'+link('research.html',u['view_research'],'social-button primary')+link(prefix+PROFILE['cv'][lang],u['download'],'social-button','download="Mateus-Benvenuti-CV.pdf"')+'</div>'
        intro=f'<section class="profile" aria-labelledby="about-title"><img class="profile-photo" src="{prefix}assets/profile-transparent.png" alt="{u["portrait"]}" width="248" height="248"><div><h1 id="about-title">{h["title"]}</h1><p class="role-line">{h["role"]}</p>{paragraphs(h["paragraphs"])}{actions}<p class="detail cv-note">{u["cv_note"]}</p>{contacts(u,prefix)}</div></section>'
        cards=''.join(card(p,lang,prefix,True) for p in DATA['projects'])
        return intro+f'<section class="featured" aria-labelledby="featured-title"><div class="section-heading"><h2 id="featured-title">{u["featured"]}</h2>{link("projects.html",u["all_projects"])}</div><div class="work-grid">{cards}</div></section>'
    if page=='projects':
        filters={
            'en': [('all','All'),('automation','Automation'),('analysis','Analysis'),('research','Research'),('dashboard','Dashboard')],
            'pt': [('all','Todos'),('automation','Automação'),('analysis','Análise'),('research','Pesquisa'),('dashboard','Painéis')],
        }
        filter_buttons=[]
        for key,label in filters[lang]:
            active=key=='all'
            cls='active' if active else ''
            pressed='true' if active else 'false'
            filter_buttons.append('<button type="button" data-filter="'+key+'" class="'+cls+'" aria-pressed="'+pressed+'" onclick="filterProjects(\''+key+'\')">'+escape(label)+'</button>')
        filter_html='<div class="project-filters" role="group" aria-label="'+escape(u['nav'][page])+'">'+''.join(filter_buttons)+'</div>'
        return f'<h1>{u["nav"][page]}</h1><p>{u["projects_intro"]}</p>{filter_html}<div class="work-grid">'+''.join(card(p,lang,prefix) for p in DATA['projects'])+'</div>'
    if page=='research':
        r=u['research']
        sections=''.join(f'<section class="research-step"><h3>{title}</h3><p>{text}</p></section>' for title,text in r['stages'])
        return f'<article class="text-page"><h1>{u["nav"][page]}</h1><p class="role-line">{r["current"]}</p><h2>{u["research_title"]}</h2><p class="detail">{r["status"]}</p><p>{r["supervisor"]}: <a href="https://thiagorr162.github.io/">Prof. Thiago Rodrigo Ramos</a> · UFSCar</p><div class="research-steps">{sections}</div>{link(PROFILE["github"]+"/genetics",r["repository"],'social-button github-link', 'target="_blank" rel="noopener noreferrer"')}{tags(r["topics"])}</article>'
    if page=='background':
        b=u['background']
        timeline=''.join(f'<li><p class="detail">{date}</p><h3>{title}</h3><p>{institution}</p><p>{desc}</p></li>' for date,title,institution,desc in b['timeline'])
        return f'<article class="text-page"><h1>{u["nav"][page]}</h1><h2>{b["title"]}</h2><ol class="timeline">{timeline}</ol><section><h2>{b["skills"]}</h2><h3>{b["programming"]}</h3>{tags(b["skill_tools"])}<h3>{b["statistics"]}</h3>{tags(b["skill_stats"])}</section><h2>{b["languages"]}</h2><p>{b["language_text"]}</p>{cv_links(u,prefix,lang)}</article>'
    if page=='contact':
        c=u['contact']
        copy_label='Copiar email' if lang=='pt' else 'Copy email'
        copied_label='Copiado' if lang=='pt' else 'Copied'
        copy_button=f'<button class="social-button copy-email" type="button" data-copy-email="{escape(PROFILE["email"], quote=True)}" data-copied="{copied_label}">{copy_label}</button>'
        return f'<article class="text-page"><h1>{u["nav"][page]}</h1><p>{c["intro"]}</p><p>{link("mailto:"+PROFILE["email"],PROFILE["email"],"email-link")}</p><div class="social-links">{copy_button}</div><p class="detail">{c["location"]}</p>{contacts(u,prefix)}<h2>{c["documents"]}</h2>{cv_links(u,prefix,lang)}</article>'
    if page=='presentations':
        sections=''.join(f'<section aria-labelledby="{info["id"]}"><h2 id="{info["id"]}">{escape(info["title"])}</h2><p>{escape(info["description"])}</p><p class="detail">{escape(info["language"])}</p>{link(info["url"],info["link"],"social-button github-link", 'target="_blank" rel="noopener noreferrer"')}</section>' for info in u[page])
        return f'<article class="text-page"><h1>{u["nav"][page]}</h1>{sections}</article>'
    info=u[page]
    repo='prog-estat'
    anchor='statistical-programming-title'
    return f'<article class="text-page"><h1>{u["nav"][page]}</h1><section aria-labelledby="{anchor}"><h2 id="{anchor}">{info["title"]}</h2><p>{info["description"]}</p><p class="detail">{info["language"]}</p>{link(PROFILE["github"]+"/"+repo,info["link"],"social-button github-link", 'target="_blank" rel="noopener noreferrer"')}</section></article>'


for lang in ['en','pt']:
    u=DATA[lang];prefix='../' if lang=='pt' else '';folder=ROOT/'pt' if lang=='pt' else ROOT
    folder.mkdir(exist_ok=True)
    for page,title in u['nav'].items():
        nav='\n'.join(link(p+'.html',label,extra='aria-current="page"' if p==page else '') for p,label in u['nav'].items())
        languages='<span class="language-switch" role="group" aria-label="'+u['language']+'">'+(' <span aria-current="true" lang="en">EN</span> | '+link('pt/'+page+'.html','PT',extra='lang="pt-BR" hreflang="pt-BR"') if lang=='en' else link('../'+page+'.html','EN',extra='lang="en" hreflang="en"')+' | <span aria-current="true" lang="pt-BR">PT</span>')+'</span>'
        github_header_btn = link_with_icon(PROFILE['github'], 'GitHub', 'github', 'social-button', 'target="_blank" rel="noopener noreferrer"')
        linkedin_header_btn = link_with_icon(PROFILE['linkedin'], 'LinkedIn', 'linkedin', 'social-button', 'target="_blank" rel="noopener noreferrer"')
        html=f'''<!doctype html>
<html lang="{'pt-BR' if lang=='pt' else 'en'}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#ffffff">
  <meta name="description" content="{title} — {NAME} · {u['affiliation']}">
  <title>{title} | {NAME}</title>
  <link rel="alternate" hreflang="en" href="{prefix}{page}.html">
  <link rel="alternate" hreflang="pt-BR" href="{'' if lang=='pt' else 'pt/'}{page}.html">
  <link rel="stylesheet" href="{prefix}style.css?v=20261217">
  <script src="{prefix}script.js?v=20261217-2"></script>
  <script src="{prefix}search-data.js?v=20261217-2" defer></script>
  <script src="{prefix}search.js?v=20261217-2" defer></script>
</head>
<body>
  <a class="skip-link" href="#content">{u['skip']}</a>
  <header class="top-bar"><div class="top-bar-inner"><div class="top-bar-left"><a class="site-name" href="{prefix if prefix else ''}index.html">{NAME}</a></div><nav aria-label="{u['navigation']}">
    {nav}
</nav><div class="top-bar-right">
    {linkedin_header_btn}
    {github_header_btn}
    <button class="search-toggle" type="button" aria-haspopup="dialog" aria-controls="site-search" aria-keyshortcuts="Control+k Meta+k" aria-label="{u['search']} (Ctrl K / Cmd K)" title="{u['search']} (Ctrl K / Cmd K)" hidden><kbd>Ctrl K</kbd> {icon('search')}</button>
    <button class="theme-toggle" type="button" aria-pressed="false" aria-label="{u['dark']}" title="{u['theme']}" hidden>{icon('theme')}</button>
    {languages}
  </div></div></header>
  <div class="site">
    <main id="content">{body(page,lang,prefix)}</main>
    <footer><span>© <span id="year">2026</span> {NAME}</span><button class="back-to-top" type="button" aria-label="{'Voltar ao topo' if lang=='pt' else 'Back to top'}">↑</button></footer>
  </div>
</body>
</html>
'''
        (folder/(page+'.html')).write_text(html)

search={}
for lang in ['en','pt']:
    u=DATA[lang]
    entries=[{'title':title,'url':page+'.html','description':u['affiliation']} for page,title in u['nav'].items()]
    for p in DATA['projects']:
        entries.append({'title':p[lang]['title'],'url':'projects.html#'+p['id'],'description':p[lang]['summary']+' · '+' '.join(p['tech'])})
    entries.extend([
        {'title':u['research_title'],'url':'research.html','description':'CNPq · '+' · '.join(u['research']['topics'])},
        {'title':u['notes']['title'],'url':'notes.html#statistical-programming-title','description':'Thiago Rodrigo Ramos'},
        {'title':u['view_cv'],'url':('../' if lang=='pt' else '')+PROFILE['cv'][lang],'description':u['cv_note']},
    ])
    entries.extend({'title':info['title'],'url':'presentations.html#'+info['id'],'description':info['description']} for info in u['presentations'])
    search[lang]={'entries':entries,'ui':dict(u['search_ui'],title=u['search'])}
(ROOT/'search-data.js').write_text('// Generated by tools/build_site.py.\nwindow.siteSearch = ' + json.dumps(search, ensure_ascii=False, indent=2) + ';\n')
print('Built 14 pages and bilingual search data.')
