"""Refresh only public metadata. No user data or app source is needed."""
import hashlib, html, json, pathlib, re, urllib.request, time
root=pathlib.Path(__file__).resolve().parent
dest=root/'recent.tsv'
def fetch():
    url='https://pdan.com.cn/wp-json/wp/v2/posts?per_page=100&page=1&_fields=id,date,title,content,tags,categories'
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Feishu-Sticker-Catalog/1.2'}),timeout=30) as response:
                return json.loads(response.read(5_000_000))
        except Exception:
            if attempt==2:raise
            time.sleep(5)
def clean(text):
    return ' '.join(html.unescape(text).split())[:180]
def generate(posts):
    items={}
    albums=[]
    for p in posts:
        body=p['content']['rendered']
        title=clean(p['title']['rendered'])
        keys=clean(' '.join(re.findall(r'关键词[：:]([^<\n]+)',body)))
        if re.search(r'压缩成gif|一整集压缩|低俗|清朝老图|污污|成人限定|18禁|血腥|色情',title+keys,re.I):continue
        links=re.findall(r'<img\b[^>]*?\ssrc="(https://(?:img\.pdan\.com\.cn/pdan|pdan\.com\.cn/wp-content/uploads)/20\d\d/\d{1,2}[a-z]*/[a-zA-Z0-9_.-]+\.(?:png|gif|jpe?g))"',body,re.I)
        albums.append([(url,'\t'.join(('皮蛋',p['date'][:7]+' · '+title,keys,url))) for url in links])
    for n in range(max(map(len,albums),default=0)):
        for a in albums:
            if n<len(a):items.setdefault(*a[n])
    if len(items)<30:raise ValueError('Unexpected source response. Keeping current feed.')
    if dest.exists():
        for line in dest.read_text(encoding='utf8').splitlines():
            items.setdefault(line.split('\t')[-1],line)
    data=('\n'.join(list(items.values())[:3000])+'\n').encode()
    assert len(data)<2_000_000
    dest.write_bytes(data)
    path=root/'updates.json'
    info=json.loads(path.read_bytes()) if path.exists() else {}
    info['catalog']=hashlib.sha256(data).hexdigest()
    path.write_text(json.dumps(info,indent=2)+'\n',encoding='utf8',newline='\n')
    print('Catalog entries:',data.count(b'\n'))
if __name__=='__main__':generate(fetch())
