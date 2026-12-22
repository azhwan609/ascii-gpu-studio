import pathlib

p = pathlib.Path("index.html")
t = p.read_text(encoding="utf-8")

NEW_HANDLER = '''$("json").onclick=()=>{
  const btn=$("json");
  const savePNG=()=>{const a=document.createElement("a");a.download="ascii-gpu.png";a.href=cv.toDataURL("image/png");a.click();msg("PNG saved")};
  try{
    if(!window.MediaRecorder||!cv.captureStream)throw new Error("no recorder");
    let mime="video/webm;codecs=vp9";if(!MediaRecorder.isTypeSupported(mime))mime="video/webm";if(!MediaRecorder.isTypeSupported(mime))throw new Error("no webm");
    const rec=new MediaRecorder(cv.captureStream(60),{mimeType:mime,videoBitsPerSecond:16000000});
    const chunks=[];rec.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
    const old=btn.textContent;btn.disabled=true;let left=5;btn.textContent="● Recording "+left+"s";
    const iv=setInterval(()=>{left--;if(left>0)btn.textContent="● Recording "+left+"s"},1000);
    rec.onstop=()=>{clearInterval(iv);btn.disabled=false;btn.textContent=old;const blob=new Blob(chunks,{type:"video/webm"});const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download="ascii-gpu-studio.webm";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000);msg("Animated video saved")};
    rec.start(200);setTimeout(()=>{if(rec.state!=="inactive")rec.stop()},5000);
  }catch(e){savePNG()}
};'''

OLD_HANDLER = '''$("json").onclick=async()=>{
  const out=JSON.stringify({preset:PRESET_NAMES[CUR.preset],...S});
  try{await navigator.clipboard.writeText(out);msg("Settings copied")}catch{msg(out)}
};'''

reps = [
 ('<button id="json">Copy JSON</button>', '<button id="json">&#11015; Download</button>'),
 (OLD_HANDLER, NEW_HANDLER),
]
for a, b in reps:
    assert t.count(a) == 1, "anchor not unique: " + a[:50] + " x" + str(t.count(a))
    t = t.replace(a, b, 1)

assert "Copy JSON" not in t and "Recording " in t
p.write_text(t, encoding="utf-8")
print("download button added ok")
