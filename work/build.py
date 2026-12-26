import json,re,sys
GRAY={"color":{"rgbColor":{"red":0.7176471,"green":0.7176471,"blue":0.7176471}}}
DARK={"color":{"rgbColor":{"red":0.12156863,"green":0.12156863,"blue":0.12156863}}}
FONT={"fontSize":{"magnitude":10,"unit":"PT"},"weightedFontFamily":{"fontFamily":"Times New Roman","weight":400}}
def rng(a,b): return {"startIndex":a,"endIndex":b}
def ts(a,b,style,fields): return {"updateTextStyle":{"range":rng(a,b),"textStyle":style,"fields":fields}}
def base(a,b,color=None):
    st=dict(FONT,bold=False)
    if color: st["foregroundColor"]=color
    return ts(a,b,st,"bold,foregroundColor,fontSize,weightedFontFamily")
def parse(t):
    out='';bs=[];i=0
    while True:
        j=t.find('**',i)
        if j<0: out+=t[i:];break
        out+=t[i:j];k=t.find('**',j+2);s=len(out);out+=t[j+2:k];bs.append((s,len(out)));i=k+2
    return out,bs
def bullets(start,end,paras,color=None):
    reqs=[{"deleteContentRange":{"range":rng(start,end-1)}}]
    txts=[];bl=[];pos=0
    for p in paras:
        t,b=parse(p);bl+= [(pos+x,pos+y) for x,y in b];txts.append(t);pos+=len(t)+1
    full="\n".join(txts)
    reqs.append({"insertText":{"location":{"index":start},"text":full}})
    reqs.append(base(start,start+len(full),color))
    for x,y in bl: reqs.append(ts(start+x,start+y,{"bold":True},"bold"))
    return reqs
def skill(start,end,label,items):
    t=label+": "+" | ".join(items)
    reqs=[{"deleteContentRange":{"range":rng(start,end-1)}},{"insertText":{"location":{"index":start},"text":t}},base(start,start+len(t)),
          ts(start,start+len(label),{"bold":True},"bold")]
    p=len(label)+2
    for k,it in enumerate(items):
        p+=len(it)
        if k<len(items)-1:
            reqs.append(ts(start+p+1,start+p+2,{"bold":True,"foregroundColor":GRAY},"bold,foregroundColor"));p+=3
    return reqs,len(t)
def header(start,end,left,sub,right):
    t=left+" | "+sub+"\t"+right
    reqs=[{"deleteContentRange":{"range":rng(start,end-1)}},{"insertText":{"location":{"index":start},"text":t}},base(start,start+len(t)),
      ts(start,start+len(left),{"bold":True},"bold"),
      ts(start+len(left)+1,start+len(left)+2,{"bold":True,"foregroundColor":GRAY},"bold,foregroundColor"),
      ts(start+len(left)+3+len(sub),start+len(t),{"bold":True},"bold")]
    return reqs
def build(spec):
    ops=[] # (start, reqs)
    for (s,e),(label,items) in zip([(514,627),(627,728),(728,836),(836,951)],spec['skills']):
        r,n=skill(s,e,label,items);ops.append((s,r));print(label+": "+" | ".join(items),len(label+": "+" | ".join(items)),file=sys.stderr)
    for (s,e),p in zip([(1043,1259),(1259,1428),(1428,1645)],spec['w26']): ops.append((s,bullets(s,e,[p],DARK)))
    for (s,e),p in zip([(1724,1931),(1931,2160),(2160,2382)],spec['w25']): ops.append((s,bullets(s,e,[p])))
    ops.append((2476,bullets(2476,2662,[spec['ta']])))
    slots=[((2672,2741),[(2741,2932),(2932,3095)]),((3095,3196),[(3196,3400)]),((3400,3476),[(3476,3667)]),((3667,3771),[(3771,3984)])]
    projs=spec['projects']
    n=len(projs)
    if n<4:
        st=slots[n][0][0]
        ops.append((st-1,[{"deleteContentRange":{"range":rng(st-1,3983)}}]))
    for i,(h,bs) in enumerate(slots[:n]):
        left,sub,right,bl=projs[i]
        ops.append((h[0],header(h[0],h[1],left,sub,right)))
        if i==0:
            ops.append((bs[0][0],bullets(bs[0][0],bs[0][1],[bl[0]])))
            if len(bl)>=2: ops.append((bs[1][0],bullets(bs[1][0],bs[1][1],[bl[1]])))
            else: ops.append((bs[1][0],[{"deleteContentRange":{"range":rng(bs[1][0],bs[1][1])}}]))
        else:
            ops.append((bs[0][0],bullets(bs[0][0],bs[0][1],bl)))
    ops.sort(key=lambda x:-x[0])
    reqs=[r for _,rs in ops for r in rs]
    return reqs
if __name__=="__main__":
    spec=json.load(open(sys.argv[1]));r=build(spec)
    json.dump(r,open(sys.argv[2],'w'),separators=(',',':'));print(len(json.dumps(r)),file=sys.stderr)
