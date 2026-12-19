import sys, base64

def must(c,m):
    if not c: print('FAIL:',m); sys.exit(1)

def b64(p):
    return base64.b64encode(open(p,'rb').read()).decode()

# ---------------- DESKTOP ----------------
p='assets/hero.svg'; s=open(p).read()
def rep(o,n,l):
    global s
    must(o in s,'desk '+l); s=s.replace(o,n,1)

rep('<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.3" cy="1.3" r="1" fill="#f1ede5" fill-opacity=".045"/></pattern>',
    '<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.3" cy="1.3" r="1" fill="#f1ede5" fill-opacity=".045"/></pattern>'
    '<pattern id="dotsP" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.3" cy="1.3" r="1.05" fill="#f1ede5" fill-opacity=".10"/></pattern>',
    'dotsP')

rep('x="676" y="86" width="190" height="252" preserveAspectRatio="xMidYMin slice"',
    'x="686.1" y="105.4" width="169.77" height="185.21" preserveAspectRatio="none"', 'image geom')

old_g = ('<g clip-path="url(#pw)"><use xlink:href="#ph"/><rect x="676" y="86" width="190" height="252" fill="url(#ww)"/>'
         '<rect x="676" y="86" width="190" height="252" fill="url(#vt)"/><rect x="676" y="230" width="190" height="108" fill="url(#fade)"/>'
         '<rect x="676" y="278" width="190" height="60" fill="url(#vw)"/></g>')
new_g = ('<g clip-path="url(#pw)">'
         '<rect x="676" y="86" width="190" height="252" fill="url(#dotsP)"/>'
         '<rect x="676" y="86" width="190" height="252" fill="url(#ww)"/>'
         '<use xlink:href="#ph"/>'
         '<rect x="676" y="240" width="190" height="98" fill="url(#fade)"/>'
         '<rect x="676" y="272" width="190" height="66" fill="url(#vw)"/></g>')
rep(old_g, new_g, 'portrait group')

rep('<rect x="676" y="86" width="48" height="252" fill="url(#edge)"/>\n', '', 'drop dark edge')
rep('<rect x="676" y="86" width="36" height="252" fill="url(#vg)"/>',
    '<rect x="676" y="86" width="30" height="252" fill="url(#vg)"/>', 'vg width')

i = s.find('data:image/webp;base64,')+len('data:image/webp;base64,')
j = s.find('"', i)
s = s[:i] + b64('/tmp/port-desk4.webp') + s[j:]
open(p,'w').write(s)
print('desktop patched')

# ---------------- MOBILE ----------------
p='assets/hero-mobile.svg'; s=open(p).read()
def rep2(o,n,l):
    global s
    must(o in s,'mobile '+l); s=s.replace(o,n,1)

rep2('<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.3" cy="1.3" r="1" fill="#f1ede5" fill-opacity=".045"/></pattern>',
     '<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.3" cy="1.3" r="1" fill="#f1ede5" fill-opacity=".045"/></pattern>'
     '<pattern id="dotsP" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.3" cy="1.3" r="1.05" fill="#f1ede5" fill-opacity=".10"/></pattern>',
     'dotsP')

rep2('x="0" y="40" width="440" height="196" preserveAspectRatio="xMidYMin slice"',
     'x="142.2" y="48" width="155.63" height="169.77" preserveAspectRatio="none"', 'image geom')

rep2('<g clip-path="url(#pw)"><use xlink:href="#ph"/></g>',
     '<g clip-path="url(#pw)"><rect x="0" y="40" width="440" height="196" fill="url(#dotsP)"/><use xlink:href="#ph"/>'
     '<rect x="0" y="150" width="440" height="86" fill="url(#fade)"/></g>', 'portrait group')

rep2('<rect x="0" y="40" width="440" height="62" fill="url(#ft)"/>\n', '', 'drop ft')
rep2('<rect x="0" y="170" width="440" height="66" fill="url(#fade)"/>\n', '', 'drop dup fade')

i = s.find('data:image/webp;base64,')+len('data:image/webp;base64,')
j = s.find('"', i)
s = s[:i] + b64('/tmp/port-mob4.webp') + s[j:]
open(p,'w').write(s)
print('mobile patched')
