import json, pathlib, urllib.request, urllib.parse, xml.etree.ElementTree as ET, re, html, time
ROOT=pathlib.Path("assets/journal-index")
ROOT.mkdir(parents=True,exist_ok=True)
JOURNALS=[("ad","American Digits","americandigits.com","3069-0900"),("rx","Robotics Xplore","roboticsxplore.com","3071-0790"),("svtr","Silicon Valley Tech Review","siliconvalley.onl","3069-3276"),("nexg","NEXG AI Review of America","nexgaireview.com","3143-1593"),("ei","Engineering International","ei.observer","2409-3629"),("ajtp","American Journal of Trade and Policy","ajtp.us","2313-4755")]
NS={"o":"http://www.openarchives.org/OAI/2.0/","dc":"http://purl.org/dc/elements/1.1/"}
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"AOP Scholarly Search metadata harvester (info@americanobserver.press)"})
    with urllib.request.urlopen(req,timeout=45) as r: return r.read(),r.url
def xml(base,params):
    return ET.fromstring(get(base+"?"+urllib.parse.urlencode(params))[0])
def clean(s): return html.unescape(re.sub(r"<[^>]+>"," ",s or "")).strip()
def harvest(base,name,issn):
    rows=[]; params={"verb":"ListRecords","metadataPrefix":"oai_dc"}; seen=set()
    while True:
        root=xml(base,params)
        err=root.find("o:error",NS)
        if err is not None:
            if err.get("code")=="noRecordsMatch": return rows
            raise ValueError(err.text)
        listing=root.find("o:ListRecords",NS)
        if listing is None: raise ValueError("No ListRecords")
        for rec in listing.findall("o:record",NS):
            header=rec.find("o:header",NS)
            if header is not None and header.get("status")=="deleted": continue
            md=rec.find("o:metadata",NS)
            if md is None: continue
            def vals(k): return [clean(x.text) for x in md.findall(".//dc:"+k,NS) if x.text]
            ids=vals("identifier"); title=vals("title")
            url=next((x for x in ids if x.startswith("https://") and "/article/view/" in x),None) or next((x for x in ids if x.startswith(("https://","http://"))),None)
            doi=next((m.group(0) for x in ids if (m:=re.search(r"10\.\d{4,9}/[^\s]+",x))),"")
            if not title or not url: continue
            rows.append(dict(title=title[0],url=url,authors=vals("creator"),abstract=" ".join(vals("description")),keywords=vals("subject"),doi=doi,date=next(iter(vals("date")),""),journal=name,issn=issn,source=" ".join(vals("source")),type="journal"))
        token=listing.findtext("o:resumptionToken",default="",namespaces=NS).strip()
        if not token: return rows
        if token in seen: raise ValueError("Repeated token")
        seen.add(token); params={"verb":"ListRecords","resumptionToken":token}; time.sleep(1)
failed=[]
for code,name,host,issn in JOURNALS:
    try:
        home,final=get("https://"+host+"/")
        paths=[final.rstrip("/")+"/oai","https://"+host+"/oai","https://"+host+"/index.php/index/oai"]
        for p in re.findall(r'https?://[^"\s<>]+/index\.php/[^/"\s<>]+',home.decode("utf-8","replace")):
            paths.append(p+"/oai")
        errors=[]
        for base in dict.fromkeys(paths):
            try:
                rows=harvest(base,name,issn)
                if not rows: raise ValueError("Empty archive; retaining previous data")
                unique={r["doi"].lower() or r["url"]:r for r in rows}
                (ROOT/(code+".json")).write_text(json.dumps(list(unique.values()),ensure_ascii=False,separators=(",",":")),encoding="utf-8")
                print(name,len(unique),base,flush=True); break
            except Exception as e: errors.append(str(e))
        else: raise RuntimeError("; ".join(errors))
    except Exception as e:
        failed.append(name); print("FAILED",name,e,flush=True)
if failed: raise SystemExit("Incomplete harvest: "+", ".join(failed))
