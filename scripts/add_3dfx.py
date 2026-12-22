import pathlib

p = pathlib.Path("index.html")
t = p.read_text(encoding="utf-8")

OLD_BLOCK = '''  vec2 nq=local*2.;vec3 nn=vec3(nq,sqrt(max(0.,1.-dot(nq,nq))));
  if(d3>.5){
    float ex=dot(texture2D(tex,clamp(c+vec2(cell,0.),vec2(0.),res)/res).rgb,vec3(.299,.587,.114));
    float ey=dot(texture2D(tex,clamp(c+vec2(0.,cell),vec2(0.),res)/res).rgb,vec3(.299,.587,.114));
    nn=normalize(nn+vec3((ex-l)*4.8,(ey-l)*4.8,0.));
  }
  float dif=max(dot(nn,normalize(vec3(-.4,.6,.7))),0.);
  float spec=pow(max(dot(nn,normalize(vec3(-.4,.6,1.7))),0.),24.);
  float fres=pow(1.-nn.z,2.);
  outc=outc*mix(1.,.30+.85*dif,d3)+spec*d3*1.5*on+fres*d3*ink*.8;'''

NEW_BLOCK = '''  vec2 nq=local*2.;vec3 nn=vec3(nq,sqrt(max(0.,1.-dot(nq,nq))));
  vec3 nnH=nn;
  if(d3>.5){
    float ex=dot(texture2D(tex,clamp(c+vec2(cell,0.),vec2(0.),res)/res).rgb,vec3(.299,.587,.114));
    float ey=dot(texture2D(tex,clamp(c+vec2(0.,cell),vec2(0.),res)/res).rgb,vec3(.299,.587,.114));
    nnH=normalize(nn+vec3((ex-l)*4.8,(ey-l)*4.8,0.));
  }
  float dif=max(dot(nnH,normalize(vec3(-.4,.6,.7))),0.);
  float spec=pow(max(dot(nnH,normalize(vec3(-.4,.6,1.7))),0.),24.);
  float fres=pow(1.-nnH.z,2.);
  if(d3>.5&&d3fx<.5){outc=outc*(.30+.85*dif)+spec*1.5*on+fres*ink*.8;}
  else if(d3>.5&&d3fx<1.5){float gd=max(dot(nn,normalize(vec3(-.4,.6,.7))),0.);float gs=pow(max(dot(nn,normalize(vec3(-.4,.6,1.7))),0.),60.);outc=outc*(.45+.75*gd)+gs*1.8*on+pow(1.-nn.z,3.)*vec3(.6,.85,1.)*.9*on;}
  else if(d3>.5&&d3fx<2.5){vec3 env=hsv2rgb(vec3(fract(.55+nnH.x*.25+nnH.y*.15),.65,.9));outc=mix(outc,env*(.35+.9*dif),.55*on)+spec*1.6*on;}
  else if(d3>.5&&d3fx<3.5){outc=outc*(.35+.8*dif)+ink*pow(l,3.)*1.2*on+fres*vec3(.2,.9,1.)*1.1*on;}
  else if(d3>.5&&d3fx<4.5){float hl=.75+.25*sin(p.y*1.5-tt*6.);outc=(outc*(.4+.7*dif)+fres*vec3(.3,.9,1.)*1.2*on)*hl+vec3(.05,.25,.3)*on;}
  else if(d3>.5&&d3fx<5.5){vec3 fn=normalize(vec3(floor(nnH.xy*3.)/3.,nnH.z));float fd=max(dot(fn,normalize(vec3(-.4,.6,.7))),0.);float fs2=pow(max(dot(fn,normalize(vec3(-.4,.6,1.7))),0.),90.);outc=outc*(.3+1.0*fd)+fs2*2.2*on+fres*ink*.7;}
  else if(d3>.5&&d3fx<6.5){vec3 ln=normalize(nnH+vec3(vnoise(id*2.+tt*.8)-.5,vnoise(id*2.+31.7-tt*.7)-.5,0.)*1.4);float ld=max(dot(ln,normalize(vec3(-.4,.6,.7))),0.);float ls=pow(max(dot(ln,normalize(vec3(-.4,.6,1.7))),0.),30.);outc=outc*(.3+.95*ld)+ls*1.7*on;}
  else if(d3>.5&&d3fx<7.5){float lq=floor(l*6.)/6.;outc=ink*on*(.35+lq*1.1)+spec*on;}
  else if(d3>.5&&d3fx<8.5){vec3 ca=pal(clamp(l+.07,0.,1.));vec3 cb=pal(clamp(l-.07,0.,1.));outc=vec3(ca.r,outc.g,cb.b)*(.4+.8*dif)+spec*on;}
  else if(d3>.5&&d3fx<9.5){float topo=smoothstep(.0,.08,abs(fract(l*7.)-.5));outc=outc*(.25+.9*dif)*(.55+.45*topo)+spec*1.2*on;}
  else if(d3>.5){vec3 pb=hsv2rgb(vec3(fract(l*.7+nnH.x*.25+tt*.04),.85,1.));outc=mix(outc,pb,.5*on)*(.35+.85*dif)+spec*1.4*on+fres*pb*.6;}'''

reps = [
 ('<button id="motionNext">›</button></label>',
  '<button id="motionNext">›</button></label>\n<label class="cy">3D FX <button id="d3fxPrev">‹</button><span id="d3fxLbl"></span><button id="d3fxNext">›</button></label>'),
 ('const LISTS={',
  'const D3_NAMES=["Relief","Glass Bubble","Chrome Metal","Neon Depth","Hologram","Crystal Gem","Liquid Metal","Voxel Pop","Anaglyph","Topo Relief","Plasma 3D"];\nconst LISTS={'),
 ('motion:MOTION_NAMES}', 'motion:MOTION_NAMES,d3fx:D3_NAMES}'),
 ('const CUR={preset:0,mode:0,palette:0,motion:0};', 'const CUR={preset:0,mode:0,palette:0,motion:0,d3fx:0};'),
 ('["preset","mode","palette","motion"].forEach(k=>{', '["preset","mode","palette","motion","d3fx"].forEach(k=>{'),
 ('  $(k+"Next").onclick=()=>cyc(k,1);\n});', '  $(k+"Next").onclick=()=>cyc(k,1);\n});\nshow("d3fx");'),
 ('speedU,d3,palAmt,vivid;', 'speedU,d3,palAmt,vivid,d3fx;'),
 ('"speedU","d3","palAmt","vivid"', '"speedU","d3","d3fx","palAmt","vivid"'),
 ('speedU:S.speedU,d3:S.d3,vivid:S.vivid', 'speedU:S.speedU,d3:(S.d3||CUR.d3fx>0)?1:0,d3fx:CUR.d3fx,vivid:S.vivid'),
 (OLD_BLOCK, NEW_BLOCK),
]
for a, b in reps:
    assert t.count(a) == 1, "anchor not unique: " + a[:60] + " x" + str(t.count(a))
    t = t.replace(a, b, 1)

assert 'Glass Bubble' in t and 'd3fxLbl' in t
p.write_text(t, encoding="utf-8")
print("10 real 3D FX added ok")
