import json, os, urllib.request, html
from pathlib import Path
def api(path):
    req=urllib.request.Request('https://api.github.com'+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(req) as r: return json.load(r)
repos=[]
for page in range(1,101):
    batch=api('/users/AashitaDash/repos?per_page=100&page='+str(page))
    repos.extend(batch)
    if len(batch)<100: break
values=[('PUBLIC REPOS',len(repos)),('STARS EARNED',sum(r['stargazers_count'] for r in repos)),('PRIMARY LANGUAGES',len({r['language'] for r in repos if r['language']}))]
latest=max(repos,key=lambda r:r['pushed_at'])['name'] if repos else 'None'
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 180"><rect width="800" height="180" rx="12" fill="#171b24"/><g font-family="monospace" fill="#e4d9f7"><text x="20" y="25" font-size="13">PLAYER TELEMETRY / PUBLIC REPOSITORIES</text>']
for i,(label,value) in enumerate(values):
    x=20+i*255
    parts.append(f'<rect x="{x}" y="40" width="245" height="85" rx="8" fill="#28243b"/><text x="{x+12}" y="65" font-size="12">{label}</text><text x="{x+12}" y="105" font-size="30" fill="#bca1ef">{value}</text>')
parts.append('<text x="20" y="153" font-size="13">LATEST PUSH / '+html.escape(latest[:70])+'</text></g></svg>')
Path('assets/telemetry.svg').write_text(''.join(parts),encoding='utf-8')
