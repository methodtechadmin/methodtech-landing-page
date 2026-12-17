import sys
# "Who we are": same header as the other sections; the original sentence becomes the intro
p = sys.argv[1]; s = open(p).read()
old = '''  <div class="t-head t-rv">
    <div class="eyebrow sep">Who we are<span class="sec-n">04 <i>/ 04</i></span></div>
    <h2>Together, we blend deep quant expertise with fintech execution.</h2>
  </div>'''
new = '''  <div class="sec-head">
    <div class="eyebrow sep">Who we are<span class="sec-n">04 <i>/ 04</i></span></div>
    <h2 class="sec-title split reveal">Meet the team.</h2>
    <p class="sec-intro fade"><b>Together, we blend deep quant expertise</b> with fintech execution.</p>
  </div>'''
assert s.count(old) == 1; s = s.replace(old, new)
a = '#team .eyebrow::before{'
assert s.count(a) == 1
s = s.replace(a, '#team .sec-head .eyebrow{margin-bottom:clamp(16px,2.6vh,32px)}\n' + a)
open(p, 'w').write(s); print('ok')
