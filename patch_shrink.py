import sys

def must(cond, msg):
    if not cond:
        print('FAIL:', msg); sys.exit(1)

# ---------------- DESKTOP ----------------
p = 'assets/hero.svg'
s = open(p).read()
orig = s

def rep(old, new, label):
    global s
    must(old in s, 'desk: ' + label)
    s = s.replace(old, new)

rep('x="596" y="0" width="284" height="424" preserveAspectRatio="xMidYMin slice"',
    'x="638" y="54" width="214" height="316" preserveAspectRatio="xMidYMin slice"', 'image')

old_panel = ('<clipPath id="pw"><rect class="wd" style="animation-delay:0.06s" x="596" y="0" width="284" height="424"/></clipPath>\n'
             '<rect x="596" y="0" width="284" height="424" fill="url(#ww)"/>\n'
             '<g clip-path="url(#pw)"><use xlink:href="#ph"/></g>\n\n'
             '<rect x="596" y="0" width="60" height="424" fill="url(#edge)"/>\n'
             '<rect x="596" y="0" width="44" height="424" fill="url(#vg)"/>\n'
             '<rect x="596" y="0" width="284" height="96" fill="url(#vt)"/>\n'
             '<rect x="596" y="0" width="284" height="424" fill="url(#fade)"/>\n'
             '<rect x="596" y="252" width="284" height="172" fill="url(#vw)"/>\n'
             '<line x1="596" y1="0" x2="596" y2="424" stroke="#e8753d" stroke-opacity=".34"/>')
new_panel = ('<rect x="600" y="20" width="280" height="384" fill="url(#ww)" opacity=".55"/>\n'
             '<clipPath id="pw"><rect class="wd" style="animation-delay:0.06s" x="638" y="54" width="214" height="316" rx="12"/></clipPath>\n'
             '<g clip-path="url(#pw)"><use xlink:href="#ph"/>'
             '<rect x="638" y="54" width="214" height="316" fill="url(#ww)"/>'
             '<rect x="638" y="54" width="214" height="316" fill="url(#vt)"/>'
             '<rect x="638" y="186" width="214" height="184" fill="url(#fade)"/>'
             '<rect x="638" y="258" width="214" height="112" fill="url(#vw)"/></g>\n'
             '<rect x="638" y="54" width="54" height="316" fill="url(#edge)"/>\n'
             '<rect x="638" y="54" width="40" height="316" fill="url(#vg)"/>\n'
             '<line x1="638" y1="54" x2="638" y2="370" stroke="#e8753d" stroke-opacity=".34"/>\n'
             '<rect x="638.5" y="54.5" width="213" height="315" rx="12" fill="none" stroke="#f1ede5" stroke-opacity=".12"/>')
rep(old_panel, new_panel, 'panel block')

rep('<text x="860" y="26" text-anchor="end" font-family="DM" font-size="9.5" letter-spacing="1.8" fill="#e8753d" opacity=".9">PORTRAIT / 01</text>',
    '<text x="852" y="394" text-anchor="end" font-family="DM" font-size="9.5" letter-spacing="1.8" fill="#e8753d" opacity=".9">PORTRAIT / 01</text>', 'caption')

rep('<rect x="0" y="0" width="596" height="44" fill="#151619"/>', '<rect x="0" y="0" width="880" height="44" fill="#151619"/>', 'header bar')
rep('<line x1="0" y1="44" x2="596" y2="44" stroke="#f1ede5" stroke-opacity=".08"/>', '<line x1="0" y1="44" x2="880" y2="44" stroke="#f1ede5" stroke-opacity=".08"/>', 'header line')
rep('<text x="572" y="26" text-anchor="end" font-family="DM" font-size="10" letter-spacing="1.8" fill="#a9a9a5">PROFILE CARD</text>',
    '<text x="854" y="26" text-anchor="end" font-family="DM" font-size="10" letter-spacing="1.8" fill="#a9a9a5">PROFILE CARD</text>', 'profile card label')
rep('<text x="572" y="118" text-anchor="end" font-family="DM" font-size="10" letter-spacing="1.6" fill="#a9a9a5">B.TECH CSE (AI-ML)</text>',
    '<text x="610" y="118" text-anchor="end" font-family="DM" font-size="10" letter-spacing="1.6" fill="#a9a9a5">B.TECH CSE (AI-ML)</text>', 'eyebrow')
rep('<rect x="352" y="134" width="220" height="1" fill="#f1ede5" opacity=".16"/>', '<rect x="390" y="134" width="220" height="1" fill="#f1ede5" opacity=".16"/>', 'eyebrow rule')

rep('<rect x="0" y="58" width="596" height="92"/>', '<rect x="0" y="58" width="610" height="92"/>', 'nl1 clip')
rep('<rect x="0" y="132" width="596" height="92"/>', '<rect x="0" y="132" width="610" height="92"/>', 'nl2 clip')

rep('<rect x="26.0" y="257.6" width="544.0" height="16.5"/>', '<rect x="26.0" y="257.6" width="584.0" height="16.5"/>', 'ticker clip')
rep('<rect x="487.5" y="252.1" width="82.5" height="34.1" fill="url(#tf2)"/>', '<rect x="527.5" y="252.1" width="82.5" height="34.1" fill="url(#tf2)"/>', 'ticker fade right')
rep('<line x1="26.0" y1="252.1" x2="570.0" y2="252.1"', '<line x1="26.0" y1="252.1" x2="610.0" y2="252.1"', 'ticker line 1')
rep('<line x1="26.0" y1="274.8" x2="570.0" y2="274.8"', '<line x1="26.0" y1="274.8" x2="610.0" y2="274.8"', 'ticker line 2')

i2 = s.find('<rect x="209" y="322"')
i3 = s.find('<rect x="392" y="322"')
must(i2 > 0 and i3 > i2, 'desk stat anchors')
end2 = s.find('</text>', s.find('LIVE DEPLOYS', i2)) + len('</text>')
end3 = s.find('</text>', s.find('HACKATHON', i3)) + len('</text>')
must(i2 < end2 <= i3 < end3, 'desk stat order')
card2 = s[i2:end2]; card3 = s[i3:end3]
s = s[:i2] + '<g transform="translate(23,0)">' + card2 + '</g>' + s[end2:i3] + '<g transform="translate(46,0)">' + card3 + '</g>' + s[end3:]

must(s != orig, 'desk changed')
open(p, 'w').write(s)
print('desktop ok; leftover 596:', s.count('596'))

# ---------------- MOBILE ----------------
p = 'assets/hero-mobile.svg'
s = open(p).read()
orig = s

def rep2(old, new, label):
    global s
    must(old in s, 'mobile: ' + label)
    s = s.replace(old, new)

rep2('x="0" y="40" width="440" height="336" preserveAspectRatio="xMidYMin slice"',
     'x="0" y="40" width="440" height="252" preserveAspectRatio="xMidYMin slice"', 'image')
rep2('<rect class="wd" style="animation-delay:0.06s" x="0" y="40" width="440" height="336"/>',
     '<rect class="wd" style="animation-delay:0.06s" x="0" y="40" width="440" height="252"/>', 'wipe clip')
rep2('<rect x="0" y="40" width="440" height="336" fill="url(#ww)"/>', '<rect x="0" y="40" width="440" height="252" fill="url(#ww)"/>', 'ww')
rep2('<rect x="0" y="40" width="440" height="336" fill="url(#vt)"/>', '<rect x="0" y="40" width="440" height="252" fill="url(#vt)"/>', 'vt')
rep2('<rect x="0" y="40" width="440" height="70" fill="url(#ft)"/>', '<rect x="0" y="40" width="440" height="62" fill="url(#ft)"/>', 'ft')
rep2('<rect x="0" y="228" width="440" height="148" fill="url(#fade)"/>', '<rect x="0" y="176" width="440" height="116" fill="url(#fade)"/>', 'fade')
rep2('<rect x="0" y="248" width="440" height="98" fill="url(#vw)"/>', '<rect x="0" y="216" width="440" height="76" fill="url(#vw)"/>', 'vw')

s = s.replace('y="330"', 'y="336"').replace('y="390"', 'y="396"')
rep2('<rect x="0" y="258" width="440" height="70"/>', '<rect x="0" y="264" width="440" height="70"/>', 'nl1 clip')
rep2('<rect x="0" y="314" width="440" height="70"/>', '<rect x="0" y="320" width="440" height="70"/>', 'nl2 clip')
rep2('<rect class="in" x="24" y="406"', '<rect class="in" x="24" y="412"', 'underline')

rep2('<rect x="24.0" y="422.0" width="392.0" height="15.8"/>', '<rect x="24.0" y="428.0" width="392.0" height="15.8"/>', 'ticker clip')
s = s.replace('y="432.0"', 'y="438.0"')
rep2('<rect x="24.0" y="416.8" width="78.8" height="32.6" fill="url(#tf)"/>', '<rect x="24.0" y="422.8" width="78.8" height="32.6" fill="url(#tf)"/>', 'tf')
rep2('<rect x="337.2" y="416.8" width="78.8" height="32.6" fill="url(#tf2)"/>', '<rect x="337.2" y="422.8" width="78.8" height="32.6" fill="url(#tf2)"/>', 'tf2')
rep2('<line x1="24.0" y1="416.8" x2="416.0" y2="416.8"', '<line x1="24.0" y1="422.8" x2="416.0" y2="422.8"', 'ticker line 1')
rep2('<line x1="24.0" y1="438.5" x2="416.0" y2="438.5"', '<line x1="24.0" y1="444.5" x2="416.0" y2="444.5"', 'ticker line 2')

i = s.find('<rect x="24" y="452"')
must(i > 0, 'mobile stat anchor')
end = s.find('</text>', s.find('HACKATHON', i)) + len('</text>')
must(end > i, 'mobile stat end')
stats = s[i:end].replace('height="74"', 'height="76"')
s = s[:i] + '<g transform="translate(0,6)">' + stats + '</g>' + s[end:]

must(s != orig, 'mobile changed')
open(p, 'w').write(s)
print('mobile ok; leftover 336/452:', s.count('height="336"'), s.count('y="452"'))
