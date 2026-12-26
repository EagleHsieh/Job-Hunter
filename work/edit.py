import json,sys
from build import bullets,DARK
def paras(path):
    d=json.load(open(path));out=[]
    for e in d['content']['tabs'][0]['documentTab']['body']['content']:
        p=e.get('paragraph')
        if p: out.append((e['startIndex'],e['endIndex'],''.join(x.get('textRun',{}).get('content','') for x in p['elements'])))
    return out
def edits(path,changes):
    """changes: list of (startswith_prefix, [new para markup], color)"""
    P=paras(path);ops=[]
    for pre,new,col in changes:
        m=[p for p in P if p[2].startswith(pre)]
        assert len(m)==1,(pre,len(m))
        s,e,_=m[0];ops.append((s,bullets(s,e,new,col)))
    ops.sort(key=lambda x:-x[0]);return [r for _,rs in ops for r in rs]
if __name__=="__main__":
    path=sys.argv[1];ch=json.load(open(sys.argv[2]))
    ch=[(a,b,DARK if c else None) for a,b,c in ch]
    json.dump(edits(path,ch),open(sys.argv[3],'w'),separators=(',',':'))
    for p in paras(path): print(p[0],p[1],repr(p[2][:70]))
