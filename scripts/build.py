import csv,io,json,pathlib,re,urllib.request,hashlib,shutil
from zoneinfo import ZoneInfo,ZoneInfoNotFoundError
root=pathlib.Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text(); pat=r'(<script id="airport-data" type="application/json">)([\s\S]*?)(</script>)'
old=json.loads(re.search(pat,html).group(2)); rows={r[1]:r for r in old['rows']}
url='https://raw.githubusercontent.com/mborsetti/airportsdata/main/airportsdata/airports.csv'
with urllib.request.urlopen(url,timeout=90) as response: raw=response.read()
reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))); count=0
for x in reader:
    icao=x['icao'].strip();z=x['tz'].strip()
    if not icao or not x['name'] or not z:continue
    try: ZoneInfo(z)
    except (ZoneInfoNotFoundError,ValueError):continue
    prior=rows.get(icao,['','','','','','']);rows[icao]=[x['iata'],icao,x['name'],x['city'] or prior[3],z,prior[5]];count+=1
if count<10000:raise RuntimeError(f'Incomplete source database: {count}')
data=json.dumps({'rows':list(rows.values()),'source':'airportsdata 전체 DB','full':True},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
html=re.sub(pat,lambda m:m[1]+data+m[3],html,count=1)
out=root/'dist';out.mkdir(exist_ok=True)
(out/'index.html').write_text(html);version=hashlib.sha256(html.encode()).hexdigest()[:16]
(out/'sw.js').write_text((root/'sw.js').read_text().replace('__BUILD__',version));
for f in ['manifest.webmanifest','icon-192.png','icon-512.png']:shutil.copy(root/f,out/f)
# preserve upstream license for the distributed data
with urllib.request.urlopen('https://raw.githubusercontent.com/mborsetti/airportsdata/main/LICENSE',timeout=45) as r:(out/'airportsdata-LICENSE.txt').write_bytes(r.read())
print(f'Built {len(rows)} airports; version {version}')
