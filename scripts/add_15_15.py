import pathlib

p = pathlib.Path("index.html")
t = p.read_text(encoding="utf-8")

NEW_PALS = ''' ,
 {n:"Neon Tokyo",c:[[.04,0,.14],[.55,.05,1],[1,.15,.6],[.2,.95,1]]},
 {n:"Sherbet Pop",c:[[.14,.02,.2],[1,.4,.35],[1,.75,.25],[.75,1,.6]]},
 {n:"Cyber Peach",c:[[.1,0,.08],[.85,.15,.55],[1,.5,.35],[1,.9,.6]]},
 {n:"Ultra Violet",c:[[.05,0,.2],[.4,.05,.95],[.8,.3,1],[1,.7,.95]]},
 {n:"Mint Mojito",c:[[.02,.1,.05],[.05,.75,.45],[.45,1,.55],[.9,1,.8]]},
 {n:"Dragon Fruit",c:[[.12,0,.1],[.9,.05,.4],[1,.35,.55],[.7,1,.5]]},
 {n:"Cotton Sky",c:[[.08,.04,.22],[.45,.35,1],[.55,.75,1],[1,.85,.95]]},
 {n:"Golden Hour Pop",c:[[.16,.03,0],[.95,.35,.05],[1,.65,.1],[1,.95,.55]]},
 {n:"Berry Blast",c:[[.08,0,.16],[.6,.05,.6],[.95,.2,.6],[1,.7,.8]]},
 {n:"Aqua Splash",c:[[0,.06,.14],[0,.5,.85],[.15,.85,1],[.75,1,.95]]},
 {n:"Coral Reef",c:[[.12,.02,.02],[.95,.25,.2],[1,.55,.35],[1,.85,.6]]},
 {n:"Lavender Haze",c:[[.1,.05,.24],[.55,.4,1],[.8,.65,1],[1,.9,1]]},
 {n:"Citrus Punch",c:[[.06,.08,0],[.7,.85,.05],[1,.8,.1],[1,.95,.5]]},
 {n:"Rose Gold Pop",c:[[.16,.04,.06],[.9,.4,.35],[1,.65,.5],[1,.9,.8]]},
 {n:"Galaxy Candy",c:[[.03,0,.18],[.35,.1,1],[1,.25,.8],[.35,1,.9]]}'''

NEW_MOTIONS = ',"spin slow","jelly","pulse wave","scan sweep","twinkle","rain fall","wave crest","spiral","ring pulse","quake","fireflies","orbit","laser sweep","aurora drift","warp pulse"'

QWARP = '''  if(motion>17.5&&motion<18.5){float a=.3*sin(tt*.7)*pulse;q=cc+mat2(cos(a),sin(a),-sin(a),cos(a))*rv;}
  if(motion>18.5&&motion<19.5)q+=vec2(sin(q.y*.05+tt*3.),cos(q.x*.05+tt*2.4))*cell*pulse*.8;
  if(motion>22.5&&motion<23.5)q.y+=tt*cell*(4.+8.*hash(vec2(floor(q.x/cell),1.7)));
  if(motion>24.5&&motion<25.5){float a=pulse*.8*sin(tt*.9+rr*.008);q=cc+mat2(cos(a),sin(a),-sin(a),cos(a))*rv;}
  if(motion>26.5&&motion<27.5)q+=(vec2(hash(vec2(floor(tt*24.),1.)),hash(vec2(floor(tt*24.),2.)))-.5)*cell*2.2*pulse;
  if(motion>28.5&&motion<29.5)q+=vec2(cos(tt*1.3),sin(tt*1.3))*cell*1.5*pulse;
  if(motion>31.5)q=cc+rv*(1.+.12*pulse*sin(tt*2.2-rr*.01));
'''

BEFF = '''  if(motion>19.5&&motion<20.5)ad+=pulse*.55*sin(rr*.045-tt*6.);
  if(motion>20.5&&motion<21.5){float v=fract(tt*.35);ad+=pulse*.7*exp(-pow((c.y/res.y-v)*6.,2.));}
  if(motion>21.5&&motion<22.5)k*=.65+.55*sin(tt*2.5+hash(id)*40.);
  if(motion>23.5&&motion<24.5)ad+=pulse*.5*sin(c.x*.02+tt*3.)*sin(c.y*.02-tt*2.);
  if(motion>25.5&&motion<26.5)ad+=pulse*.6*exp(-abs(rr-fract(tt*.8)*res.x*.6)/(res.x*.05));
  if(motion>27.5&&motion<28.5)k*=.6+.8*smoothstep(.72,.95,vnoise(id*.8+tt*.7));
  if(motion>29.5&&motion<30.5){float v=fract(tt*.45);ad+=pulse*.8*exp(-pow((c.x/res.x-v)*7.,2.));}
  if(motion>30.5&&motion<31.5)ad+=pulse*.45*(vnoise(c*.008+vec2(tt*.4,0.))-.5)*2.;
  if(motion>31.5)ad+=pulse*.3*sin(tt*2.2-rr*.01);
'''

reps = [
 (' {n:"Disco Fever",c:[[.02,0,.12],[.1,.3,1],[1,.15,.65],[1,.9,.25]]}\n];',
  ' {n:"Disco Fever",c:[[.02,0,.12],[.1,.3,1],[1,.15,.65],[1,.9,.25]]}' + NEW_PALS + '\n];'),
 ('"wobble","sparkle"];', '"wobble","sparkle"' + NEW_MOTIONS + '];'),
 ('if(motion>16.5)ad=pulse*.6*step(.97,hash(id+floor(tt*4.)));',
  'if(motion>16.5&&motion<17.5)ad=pulse*.6*step(.97,hash(id+floor(tt*4.)));'),
 ('  vec2 id=floor(q/cell);', QWARP + '  vec2 id=floor(q/cell);'),
 ('  l=clamp(l*k+ad+field*glow,0.,1.);', BEFF + '  l=clamp(l*k+ad+field*glow,0.,1.);'),
]
for a, b in reps:
    assert t.count(a) == 1, "anchor not unique: " + a[:60] + " x" + str(t.count(a))
    t = t.replace(a, b, 1)

assert 'Galaxy Candy' in t and 'warp pulse' in t
p.write_text(t, encoding="utf-8")
print("15 palettes + 15 motions added ok")
