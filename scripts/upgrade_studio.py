import pathlib

p = pathlib.Path("index.html")
t = p.read_text(encoding="utf-8")

NEW_PALS = ''' ,
 {n:"Tutti Frutti",c:[[.12,0,.22],[1,.25,.55],[1,.65,.05],[.55,1,.45]]},
 {n:"Unicorn Dream",c:[[.15,.02,.25],[.75,.25,1],[1,.5,.85],[.65,.95,1]]},
 {n:"Mango Tango",c:[[.15,.02,0],[1,.35,.05],[1,.7,.05],[1,.95,.45]]},
 {n:"Grape Soda",c:[[.08,0,.18],[.5,.1,.95],[.85,.35,1],[1,.75,.95]]},
 {n:"Laser Lemon",c:[[.05,.08,0],[.45,.85,.05],[.85,1,.15],[1,1,.7]]},
 {n:"Peach Fizz",c:[[.2,.05,.02],[1,.45,.25],[1,.65,.45],[1,.9,.75]]},
 {n:"Fairy Floss",c:[[.12,.02,.18],[.9,.35,.85],[1,.6,.8],[.85,.95,1]]},
 {n:"Disco Fever",c:[[.02,0,.12],[.1,.3,1],[1,.15,.65],[1,.9,.25]]}'''

NEW_PRESETS = ''',
 "Sugar Rush 3D":{mode:18,cell:5,contrast:1.6,density:.05,pulse:.6,glow:1,push:.7,mouseR:170,palette:34,motion:17,d3:1,vivid:1.2},
 "Unicorn Pop":{mode:20,cell:6,contrast:1.55,density:.05,pulse:.5,glow:.95,push:.6,mouseR:170,palette:35,motion:2,d3:1,vivid:1.25},
 "Disco Fever 3D":{mode:15,cell:6,contrast:1.7,density:.06,pulse:.7,glow:1,push:.9,mouseR:180,palette:41,motion:16,d3:1,vivid:1.15}'''

reps = [
 (' {n:"Blueberry Blast",c:[[.02,0,.15],[.15,.25,1],[.55,.45,1],[.55,.95,1]]}\n];',
  ' {n:"Blueberry Blast",c:[[.02,0,.15],[.15,.25,1],[.55,.45,1],[.55,.95,1]]}' + NEW_PALS + '\n];'),
 ('palette:29,motion:10,d3:1,vivid:.9}\n};',
  'palette:29,motion:10,d3:1,vivid:.9}' + NEW_PRESETS + '\n};'),
 ('  col=mix(vec3(l0),col,1.+vivid*.85);',
  '  float cmx=max(col.r,max(col.g,col.b));float cmn=min(col.r,min(col.g,col.b));float csat=(cmx-cmn)/max(cmx,.001);\n  col=mix(vec3(l0),col,1.+.12+vivid*.95*(1.3-csat));\n  col*=vec3(1.04,1.01,1.05);'),
 ('cell*2.4*(l-.5)', 'cell*3.6*(l-.5)'),
 ('(ex-l)*3.2,(ey-l)*3.2', '(ex-l)*4.8,(ey-l)*4.8'),
 ('pow(max(dot(nn,normalize(vec3(-.4,.6,1.7))),0.),40.)', 'pow(max(dot(nn,normalize(vec3(-.4,.6,1.7))),0.),24.)'),
 ('spec*d3*1.1*on+fres*d3*ink*.55', 'spec*d3*1.5*on+fres*d3*ink*.8'),
 ('  gl_FragColor=vec4(outc,1.);',
  '  float og=dot(outc,vec3(.299,.587,.114));outc=mix(vec3(og),outc,1.+.15+.25*vivid);outc=pow(clamp(outc,0.,1.6),vec3(.95));outc+=outc*outc*(.22+.30*vivid);\n  gl_FragColor=vec4(outc,1.);'),
 ('speedU:1,d3:0,vivid:.55', 'speedU:1,d3:0,vivid:.85'),
]
for a, b in reps:
    assert t.count(a) == 1, "anchor not unique: " + a[:60] + " x" + str(t.count(a))
    t = t.replace(a, b, 1)

assert 'Tutti Frutti' in t and 'Sugar Rush 3D' in t
p.write_text(t, encoding="utf-8")
print("upgraded ok, delta:", len(t))
