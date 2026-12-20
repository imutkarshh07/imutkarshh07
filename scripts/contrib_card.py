#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the contribution card SVG for the profile README.

Data comes from the GitHub GraphQL contributionsCollection for the profile owner.
Run by .github/workflows/contrib-card.yml daily; writes assets/contrib.svg and
assets/contrib-mobile.svg and nothing else.

  python3 scripts/contrib_card.py                # fetch with $GITHUB_TOKEN
  python3 scripts/contrib_card.py --input d.json # build from a cached calendar
"""
import base64, json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, 'scripts', 'fonts')
LOGIN = 'imutkarshh07'
OUT = os.path.join(ROOT, 'assets')

INK, CARD, DEEP = '#101113', '#15161a', '#0c0d0f'
TYPE, MID, DIM, ACC = '#f1ede5', '#a9a9a5', '#7d7d79', '#e8753d'
EMPTY = '#1b1c20'

def font_b64(name):
    with open(os.path.join(FONT_DIR, name), 'rb') as f:
        return base64.b64encode(f.read()).decode()

def fetch(token):
    q = ('query{user(login:"%s"){contributionsCollection{contributionCalendar{'
         'totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}' % LOGIN)
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query': q}).encode(),
        headers={'Authorization': 'bearer ' + token, 'Content-Type': 'application/json',
                 'User-Agent': 'profile-contrib-card'})
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if 'errors' in payload:
        raise SystemExit('graphql error: ' + json.dumps(payload['errors'])[:500])
    cal = payload['data']['user']['contributionsCollection']['contributionCalendar']
    return [d for w in cal['weeks'] for d in w['contributionDays']], cal['totalContributions']

def fetch_public():
    """Fallback: the same calendar GitHub renders on the public contributions page."""
    import re, datetime
    req = urllib.request.Request('https://github.com/users/%s/contributions' % LOGIN,
                                 headers={'User-Agent': 'profile-contrib-card'})
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode('utf-8', 'replace')
    cells = dict(re.findall(r'data-date="([0-9-]+)" id="(contribution-day-component-[0-9-]+)"', html))
    tips = dict(re.findall(r'for="(contribution-day-component-[0-9-]+)"[^>]*>([^<]*)</tool-tip>', html))
    days = []
    for d, cid in cells.items():
        t = tips.get(cid, '')
        if t.startswith('No contributions'):
            n = 0
        else:
            m = re.match(r'(\d+) contribution', t.strip())
            if not m:
                continue
            n = int(m.group(1))
        y, mo, da = (int(x) for x in d.split('-'))
        days.append({'date': d, 'contributionCount': n,
                     'weekday': (datetime.date(y, mo, da).weekday() + 1) % 7})
    if len(days) < 300:
        raise SystemExit('public contributions page did not parse')
    return sorted(days, key=lambda x: x['date']), None

def streaks(days):
    cur, i = 0, len(days) - 1
    if days[i]['contributionCount'] == 0:
        i -= 1                      # today may not be over yet
    while i >= 0 and days[i]['contributionCount'] > 0:
        cur += 1
        i -= 1
    best = run = 0
    for d in days:
        run = run + 1 if d['contributionCount'] > 0 else 0
        best = max(best, run)
    return cur, best

def level(n):
    if n == 0:
        return None
    if n <= 3:
        return .22
    if n <= 8:
        return .45
    if n <= 15:
        return .72
    return 1.0

MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']

def build(days, mobile=False):
    total = sum(d['contributionCount'] for d in days)
    cur, best = streaks(days)
    active = sum(1 for d in days if d['contributionCount'] > 0)
    weeks = [days[i:i + 7] for i in range(0, len(days), 7)]

    W = 440 if mobile else 880
    pad = 24 if mobile else 44
    rule_w = W - 2 * pad
    P = 9 if mobile else 12
    header_h = 84 if mobile else 96
    bar_x, bar_y, bar_h = (24 if mobile else 28), (24 if mobile else 26), (40 if mobile else 44)
    title_fs = 23 if mobile else 31
    eb_fs = 9 if mobile else 10.5
    sec_fs = 8.5 if mobile else 9.5

    cell = 5.6 if mobile else 11.0
    pitch = 7.4 if mobile else 14.0
    gw = len(weeks) * pitch - (pitch - cell)
    gx = pad if mobile else pad + 30
    gy = header_h + (96 if mobile else 104)
    gh = 7 * pitch - (pitch - cell)

    stats_y = header_h + (34 if mobile else 40)
    num_fs = 26 if mobile else 34
    lab_fs = 8.5 if mobile else 9.5
    today_count = days[-1]['contributionCount']
    stat_cols = [('TOTAL', str(total)), ('TODAY', str(today_count)),
                 ('STREAK', '%dD' % cur), ('BEST', '%dD' % best)]

    week7 = days[-7:]
    DAY = ['SU', 'MO', 'TU', 'WE', 'TH', 'FR', 'SA']
    d7_y = gy + gh + (16 if mobile else 18)
    d7_fs = 7 if mobile else 8
    d7_col = rule_w / 7.0

    legend_y = gy + gh + (14 if mobile else 16)
    H0 = legend_y + (16 if mobile else 18)
    H = H0 + 2 * P

    el = []
    # header
    el.append(f'<rect class="bar" x="{bar_x}" y="{bar_y}" width="3" height="{bar_h}" fill="{ACC}"/>')
    el.append(f'<text class="eb" x="{pad + (10 if mobile else 0)}" y="{bar_y + 14}" font-family="DM" font-size="{eb_fs}" '
              f'letter-spacing="2.4" fill="{ACC}">CONTRIBUTIONS // LAST 12 MONTHS</text>')
    el.append(f'<text class="tt" x="{pad}" y="{header_h - 20}" font-family="BC" font-weight="800" '
              f'font-size="{title_fs}" letter-spacing="-0.4" fill="{TYPE}">THE WORK, DAY BY DAY</text>')
    el.append(f'<text class="sec" x="{W - (24 if mobile else 28)}" y="{bar_y + 14}" text-anchor="end" '
              f'font-family="DM" font-size="{sec_fs}" letter-spacing="2" fill="{MID}">GITHUB</text>')
    el.append(f'<rect class="ln" x="{pad}" y="{header_h - 8}" width="{rule_w}" height="1" fill="{TYPE}" fill-opacity=".12"/>')
    tw_ = 54 if mobile else 78
    el.append(f'<rect class="tick" x="{pad}" y="{header_h - 8.5}" width="{tw_}" height="2" fill="{ACC}" opacity=".55"/>')

    # stats
    colw = rule_w / float(len(stat_cols))
    for i, (label, val) in enumerate(stat_cols):
        x = pad + colw * i
        if i:
            el.append(f'<rect x="{x - 14:.1f}" y="{stats_y - 26:.1f}" width="1" height="{30 if mobile else 34}" '
                      f'fill="{TYPE}" fill-opacity=".08"/>')
        el.append(f'<text x="{x:.1f}" y="{stats_y:.1f}" font-family="BC" font-weight="800" '
                  f'font-size="{num_fs}" letter-spacing="-.5" fill="{TYPE}">{val}</text>')
        el.append(f'<text x="{x:.1f}" y="{stats_y + (17 if mobile else 20):.1f}" font-family="DM" '
                  f'font-size="{lab_fs}" letter-spacing="2" fill="{MID}">{label}</text>')

    # month labels
    last_month = None
    for wi, week in enumerate(weeks):
        d0 = week[0]['date']
        m = int(d0[5:7]) - 1
        if m != last_month and (not mobile or m % 2 == 0):
            el.append(f'<text x="{gx + wi * pitch:.1f}" y="{gy - 8:.1f}" font-family="DM" '
                      f'font-size="{7 if mobile else 8.5}" letter-spacing="1.2" fill="{DIM}">{MONTHS[m]}</text>')
            last_month = m

    # weekday labels (desktop only)
    if not mobile:
        for row, name in ((1, 'MON'), (3, 'WED'), (5, 'FRI')):
            el.append(f'<text x="{gx - 10:.1f}" y="{gy + row * pitch + cell * 0.8:.1f}" text-anchor="end" '
                      f'font-family="DM" font-size="8" letter-spacing="1" fill="{DIM}">{name}</text>')

    # grid
    for wi, week in enumerate(weeks):
        for d in week:
            row = d['weekday']
            x = gx + wi * pitch
            y = gy + row * pitch
            op = level(d['contributionCount'])
            if op is None:
                el.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="1.6" fill="{EMPTY}"/>')
            else:
                el.append(f'<rect class="cl" style="animation-delay:-{(wi * 0.42 + row * 0.11):.2f}s" '
                          f'x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="1.6" '
                          f'fill="{ACC}" fill-opacity="{op}"/>')
    # today ring
    today = days[-1]
    tx = gx + (len(weeks) - 1) * pitch
    ty = gy + today['weekday'] * pitch
    el.append(f'<rect class="tdy" x="{tx - 1.6:.1f}" y="{ty - 1.6:.1f}" width="{cell + 3.2:.1f}" '
              f'height="{cell + 3.2:.1f}" rx="2.4" fill="none" stroke="{ACC}" stroke-width="1"/>')

    # footer row: active days on the left, last seven days in the middle, legend at the far right
    lx = W - (24 if mobile else 28)
    step = 9 if mobile else 11
    sw = max(5.0, cell * 0.7)
    more_w = 24 if mobile else 28
    less_w = 24 if mobile else 28
    legend_w = less_w + 6 + 5 * step + 6 + more_w
    f_fs = 7
    fy = legend_y + 6
    el.append(f'<text x="{lx:.1f}" y="{fy:.1f}" text-anchor="end" font-family="DM" '
              f'font-size="{f_fs}" letter-spacing="1.1" fill="{DIM}">MORE</text>')
    swatch_end = lx - more_w - 6
    swatch_start = swatch_end - 5 * step + (step - sw)
    for i, op in enumerate((None, .22, .45, .72, 1.0)):
        fill = EMPTY if op is None else ACC
        o = '' if op is None else f' fill-opacity="{op}"'
        el.append(f'<rect x="{swatch_start + i * step:.1f}" y="{fy - 7:.1f}" width="{sw:.1f}" '
                  f'height="{sw:.1f}" rx="1.4" fill="{fill}"{o}/>')
    el.append(f'<text x="{swatch_start - 6:.1f}" y="{fy:.1f}" text-anchor="end" font-family="DM" '
              f'font-size="{f_fs}" letter-spacing="1.1" fill="{DIM}">LESS</text>')

    slot = 38 if mobile else 46
    group_right = lx - legend_w - (10 if mobile else 16)
    for i, d in enumerate(week7):
        xr = group_right - (6 - i) * slot
        el.append(f'<text x="{xr - 11:.1f}" y="{fy:.1f}" text-anchor="end" font-family="DM" '
                  f'font-size="{f_fs}" letter-spacing=".9" fill="{DIM}">{DAY[d["weekday"]]}</text>')
        el.append(f'<text x="{xr:.1f}" y="{fy:.1f}" text-anchor="end" font-family="DM" '
                  f'font-size="{f_fs}" letter-spacing=".4" '
                  f'fill="{TYPE if d["contributionCount"] else DIM}">{d["contributionCount"]}</text>')

    if not mobile:
        el.append(f'<text x="{pad}" y="{fy:.1f}" font-family="DM" font-size="{f_fs}" letter-spacing="1.2" '
                  f'fill="{DIM}">{active} ACTIVE DAYS  /  UPDATED {days[-1]["date"]}</text>')

    body = '\n'.join(el)
    aria = ('Contribution card: %d contributions in the last year, %d today, current streak %d days, best streak '
            '%d days, shown as a daily grid with the last seven days counted out.' % (total, today_count, cur, best))

    css = f'''
      .lift{{animation:lft 16s cubic-bezier(.4,0,.2,1) infinite;animation-delay:-6.2s}}
      @keyframes lft{{0%,66%,100%{{transform:translateY(0)}}78%{{transform:translateY(-5px)}}90%{{transform:translateY(-3px)}}}}
      .halo{{opacity:0;animation:hlg 16s cubic-bezier(.4,0,.2,1) infinite;animation-delay:-6.2s}}
      @keyframes hlg{{0%,64%,100%{{opacity:0}}78%{{opacity:.5}}90%{{opacity:.26}}}}
      .washb{{animation:wb 11s ease-in-out infinite}}
      @keyframes wb{{0%,100%{{opacity:.75}}50%{{opacity:1}}}}
      .glow{{animation:gl 16s ease-in-out infinite alternate}}
      @keyframes gl{{from{{opacity:.35;transform:translate(0,0)}}to{{opacity:.8;transform:translate(-18px,10px)}}}}
      .sheen{{animation:sh 9.5s cubic-bezier(.45,0,.55,1) infinite}}
      @keyframes sh{{0%{{transform:translateX(-320px)}}100%{{transform:translateX({W}px)}}}}
      .gr{{animation:gr 1.6s steps(2) infinite}}
      @keyframes gr{{0%{{opacity:.5}}50%{{opacity:.62}}100%{{opacity:.5}}}}
      .pt{{animation:pt 19s linear infinite;opacity:0}}
      @keyframes pt{{0%{{transform:translateY(4px);opacity:0}}15%{{opacity:.5}}85%{{opacity:.3}}100%{{transform:translateY(-34px);opacity:0}}}}
      .cl{{animation:clp 9s ease-in-out infinite}}
      @keyframes clp{{0%,100%{{opacity:.86}}50%{{opacity:1}}}}
      .tdy{{animation:td 3.6s ease-in-out infinite}}
      @keyframes td{{0%,100%{{opacity:.18}}50%{{opacity:.85}}}}
      .tk{{animation:tk 6.5s cubic-bezier(.4,0,.6,1) infinite}}
      @keyframes tk{{0%{{transform:translateX(0);opacity:0}}12%{{opacity:.55}}88%{{opacity:.55}}100%{{transform:translateX({rule_w - tw_}px);opacity:0}}}}
      @media (prefers-reduced-motion: reduce){{*{{animation:none !important}}}}
    '''

    parts = []
    for i, (x, y, dur, d, r) in enumerate(((0.08, 0.6, 17, 3, 1.3), (0.4, 0.8, 22, 9, 1.0), (0.78, 0.62, 19, 6, 1.4))):
        parts.append(f'<circle class="pt" style="animation-duration:{dur}s;animation-delay:-{d}s" '
                     f'cx="{x * W:.0f}" cy="{y * H0:.0f}" r="{r}" fill="{ACC}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H:.0f}" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="{aria}">
<style>@font-face{{font-family:'BC';font-style:normal;font-weight:800;src:url(data:font/woff2;base64,{font_b64('bc.woff2')}) format('woff2')}}
@font-face{{font-family:'DM';font-style:normal;font-weight:400;src:url(data:font/woff2;base64,{font_b64('dm.woff2')}) format('woff2')}}
{css}
</style>
<defs>
<pattern id="grainP" width="32" height="32" patternUnits="userSpaceOnUse"><image href="data:image/png;base64,{NOISE}" width="32" height="32" preserveAspectRatio="none"/></pattern>
<radialGradient id="wash" cx="0.84" cy="0.04" r="0.95"><stop offset="0" stop-color="{ACC}" stop-opacity=".13"/><stop offset=".55" stop-color="{ACC}" stop-opacity=".035"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{ACC}" stop-opacity=".12"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<linearGradient id="sheenG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{TYPE}" stop-opacity="0"/><stop offset=".5" stop-color="{TYPE}" stop-opacity=".05"/><stop offset="1" stop-color="{TYPE}" stop-opacity="0"/></linearGradient>
<filter id="gblur" x="-25%" y="-25%" width="150%" height="150%"><feGaussianBlur stdDeviation="7"/></filter>
<clipPath id="cardclip"><rect width="{W}" height="{H0:.0f}" rx="16"/></clipPath>
</defs>
<g class="lift">
<rect class="halo" x="1" y="{P + 1}" width="{W - 2}" height="{H0 - 2:.0f}" rx="16" fill="none" stroke="{ACC}" stroke-width="2" stroke-opacity=".7" filter="url(#gblur)"/>
<g transform="translate(0,{P})">
<rect width="{W}" height="{H0:.0f}" rx="16" fill="{INK}"/>
<g clip-path="url(#cardclip)">
<rect class="washb" width="{W}" height="{H0:.0f}" fill="url(#wash)"/>
<circle class="glow" cx="{W * 0.8:.0f}" cy="{H0 * 0.12:.0f}" r="{min(W, H0) * 0.6:.0f}" fill="url(#glow)"/>
<rect class="sheen" x="0" y="0" width="{W * 0.36:.0f}" height="{H0:.0f}" fill="url(#sheenG)"/>
{''.join(parts)}
<rect class="gr" width="{W}" height="{H0:.0f}" fill="url(#grainP)" opacity=".55"/>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H0 - 0.5:.0f}" rx="16" fill="none" stroke="{TYPE}" stroke-opacity=".10"/>
{body}
</g>
</g>
</svg>
'''

NOISE = open(os.path.join(ROOT, 'scripts', 'noise.b64')).read().strip()

def main():
    args = sys.argv[1:]
    if '--input' in args:
        data = json.load(open(args[args.index('--input') + 1]))
        days = data['days'] if isinstance(data, dict) else data
    else:
        token = os.environ.get('PROFILE_TOKEN') or os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
        days = None
        if token:
            try:
                days, _ = fetch(token)
            except SystemExit as e:
                print('graphql failed (%s), falling back to the public page' % str(e)[:200])
            except Exception as e:
                print('graphql failed (%s), falling back to the public page' % str(e)[:200])
        if not days:
            days, _ = fetch_public()
    days = sorted(days, key=lambda d: d['date'])
    os.makedirs(OUT, exist_ok=True)
    for mobile, name in ((False, 'contrib.svg'), (True, 'contrib-mobile.svg')):
        svg = build(days, mobile=mobile)
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(svg)
        print(name, len(svg), 'bytes')

if __name__ == '__main__':
    main()
