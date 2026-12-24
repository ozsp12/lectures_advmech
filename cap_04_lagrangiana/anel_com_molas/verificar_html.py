"""Compara os dois presets de referência do HTML com as trajetórias Python."""
import json
import subprocess
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
HTML = ASSETS / "anel_com_molas.html"
JS = r"""
const fs=require("fs"), vm=require("vm");
const source=fs.readFileSync(process.argv[1],"utf8").split("<script>")[1].split("const select =")[0];
const ctx=vm.createContext({});
vm.runInContext(source,ctx);
const out=vm.runInContext(`[0,1].map(j=>{
  const r=newRun(MODEL,MODEL.presets[j][1],j), rows=[];
  for(let i=0;i<=720;i++){rows.push(r.state.slice());if(i<720)tickRun(r);}
  return rows;
})`,ctx);
console.log(JSON.stringify(out));
"""
def main():
    rows=np.array(json.loads(subprocess.run(["node","-e",JS,str(HTML)],check=True,text=True,capture_output=True).stdout))
    result={"comparison":"Two HTML presets vs independently integrated Python CSVs at 60 Hz for 12 s","html":HTML.name,"tolerance_absolute_per_component":1e-7,"cases":{}}
    for i,name in enumerate(['bead_displaced_12s.csv', 'ring_displaced_12s.csv']):
        csv=np.loadtxt(ASSETS/name,delimiter=",",skiprows=1)
        ref=csv[:,1:1+rows.shape[-1]]
        errs=np.max(np.abs(rows[i]-ref),axis=0)
        assert np.all(errs<1e-7), (name,errs)
        result["cases"][name]={"max_absolute_error_by_state_component":errs.tolist()}
    result["status"]="PASS"
    (ASSETS/"verificacao_html.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
