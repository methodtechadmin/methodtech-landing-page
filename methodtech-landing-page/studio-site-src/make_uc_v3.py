import sys
# Use cases v3: the current home page with the first bento-box use cases (from the backup taken before the rows redesign).
# Keeps everything else current (one-line heading, no "Not sure where you fit" line).
cur_p, bento_p, out_p = sys.argv[1:4]
cur, ben = open(cur_p).read(), open(bento_p).read()

def cut(s, a, b, start=0):
    i = s.index(a, start); j = s.index(b, i); return i, j

# CSS: use-case block
i, j = cut(cur, '.uc-head{display:grid;', '.flow{margin-top:')
bi, bj = cut(ben, '.uc-head{display:grid;', '.flow{margin-top:')
cur = cur[:i] + ben[bi:bj] + cur[j:]
# colour rules
i = cur.index('.uct.amber,.ucp.amber{'); j = cur.index('\n', cur.index(':root:not([data-theme="dark"]) :is(.uct,.ucp).amber', i)) + 1
bi = ben.index('.ucc.amber{'); bj = ben.index('\n', ben.index(':root:not([data-theme="dark"]) .ucc.amber', bi)) + 1
cur = cur[:i] + ben[bi:bj] + cur[j:]

# HTML: cards (without the "Not sure where you fit" line)
i, j = cut(cur, '  <div class="ucx fade">', '  <figure class="flow2"')
bi, bj = cut(ben, '  <ul class="uc2">', '  <div class="uc-cta fade">')
cur = cur[:i] + ben[bi:bj] + cur[j:]

# JS: drop the switcher, add the bento pointer light
i = cur.index('<script>\n/* use cases switcher */'); j = cur.index('</script>\n', i) + len('</script>\n')
cur = cur[:i] + cur[j:]
k = ben.index('/* use-case cards: soft light follows the pointer */')
glow = ben[k:ben.index('</script>', k)]
m = cur.index('<script type="module">'); e = cur.index('</script>', m)
cur = cur[:e] + '\n' + glow + cur[e:]

for bad in ('.uct', '.ucp', 'ucx', 'uc-cta fade'):
    assert bad not in cur, bad
open(out_p, 'w').write(cur)
print('ok')
