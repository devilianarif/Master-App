import {modulePlan} from '../06-components/module-manager.mjs';
import {inspectDatasheet} from '../09-data-center/datasheet-manager.mjs';
const el=id=>document.getElementById(id);
async function read(id){const f=el(id).files[0];if(!f||f.size>8*1024*1024)throw Error("Select a JSON file (max 8 MiB)");return JSON.parse(await f.text());}
function bind(button,result,inputs,action){
 let generation=0;
 for(const id of inputs)el(id).addEventListener('change',()=>{generation++;el(result).textContent="Input changed; run again.";el(button).disabled=false;});
 el(button).addEventListener('click',async()=>{const id=++generation;el(button).disabled=true;el(result).textContent="Reading local files…";try{const report=await action();if(id===generation)el(result).textContent=JSON.stringify(report,null,2);}catch{if(id===generation)el(result).textContent="Validation blocked. Check input format and required fields.";}finally{if(id===generation)el(button).disabled=false;}});
}
bind("plan","module-result",["catalog","selection"],async()=>modulePlan(await read("catalog"),await read("selection")));
bind("validate","data-result",["schema","dataset","key"],async()=>inspectDatasheet(await read("schema"),await read("dataset"),el("key").value));
