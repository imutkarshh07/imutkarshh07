import sys, base64
def must(c,m):
    if not c: print('FAIL:',m); sys.exit(1)
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()

p='assets/hero.svg'; s=open(p).read()
def rep(o,n,l):
    global s
    must(o in s,'desk '+l); s=s.replace(o,n,1)

rep('x="686.1" y="105.4" width="169.77" height="185.21" preserveAspectRatio="none"',
    'x="686.1" y="119.44" width="169.77" height="192.93" preserveAspectRatio="none"','geom')
rep('<rect x="676" y="86" width="190" height="252" fill="url(#ww)"/>',
    '<rect x="676" y="86" width="190" height="252" fill="url(#ww)" opacity=".34"/>','ww')
rep('<rect x="676" y="240" width="190" height="98" fill="url(#fade)"/>',
    '<rect x="676" y="236" width="190" height="102" fill="url(#fade)"/>','fade')
rep('<rect x="676" y="272" width="190" height="66" fill="url(#vw)"/></g>',
    '<rect x="676" y="282" width="190" height="56" fill="url(#vw)" opacity=".7"/></g>','vw')
i=s.find('data:image/webp;base64,')+len('data:image/webp;base64,'); j=s.find('"',i)
s=s[:i]+b64('/tmp/port-desk4.webp')+s[j:]
open(p,'w').write(s); print('desk ok')

p='assets/hero-mobile.svg'; s=open(p).read()
def rep2(o,n,l):
    global s
    must(o in s,'mob '+l); s=s.replace(o,n,1)
rep2('x="142.2" y="48" width="155.63" height="169.77" preserveAspectRatio="none"',
     'x="142.2" y="50" width="155.63" height="176.85" preserveAspectRatio="none"','geom')
rep2('<rect x="0" y="40" width="440" height="196" fill="url(#ww)"/>',
     '<rect x="0" y="40" width="440" height="196" fill="url(#ww)" opacity=".34"/>','ww')
rep2('<rect x="0" y="150" width="440" height="86" fill="url(#fade)"/></g>',
     '<rect x="0" y="146" width="440" height="90" fill="url(#fade)"/></g>','fade')
i=s.find('data:image/webp;base64,')+len('data:image/webp;base64,'); j=s.find('"',i)
s=s[:i]+b64('/tmp/port-mob4.webp')+s[j:]
open(p,'w').write(s); print('mob ok')
