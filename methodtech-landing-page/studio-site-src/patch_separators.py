import sys
# Section separators: each section label becomes a full-width rule with the section name left and its number right.
p = sys.argv[1]
s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

SECS = [('<div class="eyebrow">Products</div>', 'Products'), ('<div class="eyebrow">Use cases</div>', 'Use cases'),
        ('<div class="eyebrow">How it works</div>', 'How it works'), ('<div class="eyebrow">Who we are</div>', 'Who we are')]
for i, (old, name) in enumerate(SECS, 1):
    rep(old, f'<div class="eyebrow sep">{name}<span class="sec-n">0{i} <i>/ 0{len(SECS)}</i></span></div>')

css = '''/* section separators: a full-width rule that draws across when the section arrives */
.eyebrow.sep{position:relative;padding-top:clamp(16px,2vh,22px)}
.eyebrow.sep::after{content:"";position:absolute;left:0;right:0;top:-1px;height:2px;transform-origin:left;
  background:linear-gradient(var(--blue),var(--blue)) 0 0/clamp(40px,4vw,72px) 2px no-repeat,linear-gradient(color-mix(in srgb,var(--ink) 24%,transparent),color-mix(in srgb,var(--ink) 24%,transparent)) 0 1px/100% 1px no-repeat}
.eyebrow.sep .sec-n{margin-left:auto;font-weight:500;color:var(--ink)}
.eyebrow.sep .sec-n i{font-style:normal;color:var(--muted)}
.js-sep .eyebrow.sep::after{transform:scaleX(0);transition:transform 1.4s var(--ease)}
.js-sep .eyebrow.sep.in::after{transform:none}
.js-sep .eyebrow.sep::before,.js-sep .eyebrow.sep .sec-n{transition:opacity .8s var(--ease) .3s}
.js-sep .eyebrow.sep:not(.in)::before,.js-sep .eyebrow.sep:not(.in) .sec-n{opacity:0}
@media (prefers-reduced-motion:reduce){ .js-sep .eyebrow.sep::after{transform:none;transition:none} .js-sep .eyebrow.sep:not(.in)::before,.js-sep .eyebrow.sep:not(.in) .sec-n{opacity:1} }
'''
rep('#flow{position:relative;padding:16vh var(--gx) 18vh}\n', '#flow{position:relative;padding:16vh var(--gx) 18vh}\n' + css)

js = '''<script>
/* section separators draw in when they reach the viewport */
(()=>{ const els=document.querySelectorAll('.eyebrow.sep'); if(!els.length||!('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('js-sep');
  const io=new IntersectionObserver(es=>es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }),{rootMargin:'0px 0px -12% 0px'});
  els.forEach(el=>io.observe(el)); })();
</script>
</body>'''
rep('</body>', js)
open(p, 'w').write(s)
print('ok')
