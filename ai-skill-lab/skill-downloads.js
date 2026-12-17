/* AI Skill Lab — portable downloads. No third-party dependencies. */
(function(){
"use strict";
const data=window.SLA_DOWNLOAD_DATA;
if(!data)return;
const encoder=new TextEncoder();
const slug=s=>String(s||"skill").toLowerCase().replace(/[^a-z0-9-]+/g,"-").replace(/^-+|-+$/g,"").slice(0,64).replace(/-+$/,"")||"skill";
const sourceName=i=>i.cmd?i.cmd.split(":").pop():i.id;
const mode=i=>i.local?"prompt":i.type==="SuccessLabs"&&Object.prototype.hasOwnProperty.call(data.originals,sourceName(i))?"original":i.type==="SuccessLabs"&&Object.prototype.hasOwnProperty.call(data.practice,sourceName(i))?"practice":"prompt";
function makePackage(i){
  const name=slug(sourceName(i)),kind=mode(i);
  if(kind==="original"){
    const files=data.originals[sourceName(i)];
    const supplements=Object.entries(files).filter(([p])=>p!=="SKILL.md").map(([p,body])=>"\n\n---\n\n## Bundled reference: "+p+"\n\n"+body).join("");
    const original=files["SKILL.md"],match=original.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
    const portableDescription=String(i.desc||i.title).replace(/\s+/g," ").slice(0,180);
    // Keep the original instructions and all references. Only normalize native metadata;
    // retain the original source metadata in the body for traceability.
    const normalized=match?["---","name: "+name,"description: "+JSON.stringify(portableDescription),"---","",original.slice(match[0].length),"","## Original source metadata","","\x60\x60\x60yaml",match[1],"\x60\x60\x60",""].join("\n"):["---","name: "+name,"description: "+JSON.stringify(portableDescription),"---","",original].join("\n");
    return {kind,name,files:{...files,"SKILL.md":normalized},originalFiles:files,markdown:original+supplements};
  }
  if(kind==="practice"){
    const steps=data.practice[sourceName(i)];
    const desc=String(i.desc||i.title).replace(/\s+/g," ").slice(0,180);
    const markdown=[
      "---","name: "+name,"description: "+JSON.stringify(desc),"---","",
      "# "+i.title+" — portable practice edition","",
      "SuccessLabs Academy | AI Skill Lab | "+data.snapshot,
      "",
      "This member-facing practice edition is an independently adapted, standalone workflow based on the catalog outcome. It is not the private or provider-specific original and does not include its scripts, integrations, or configuration.",
      "",
      "## Purpose",desc,"",
      "## Start here",
      "Ask the learner for their real task, desired outcome, source inputs, scope, constraints, and permitted tools. Pause for missing critical inputs. Use the learner's own destinations and approved assets.",
      "",
      "## Execute the workflow",...steps.map((s,n)=>(n+1)+". "+s),"",
      "## Quality and safety checks",
      "- Distinguish verified findings from assumptions and examples. Cite reliable evidence if research is required.",
      "- Use only authorized access and sanitized or fictional data. Never request credentials in a chat or include private destinations in an export.",
      "- Obtain explicit approval before external writes, publishing, sending, or production changes. If a tool or file format is unavailable, provide an actionable manual alternative and state the limitation.",
      "- Validate the requested artifact against the learner's acceptance criteria, and list any remaining gaps.",
      "",
      "## Practice prompt",
      'Follow this skill for my next task. Begin by asking me for the inputs you need; then execute the workflow, show the deliverable, and finish with a verification checklist.',
      ""
    ].join("\n");
    return {kind,name,files:{"SKILL.md":markdown},markdown};
  }
  const markdown=[
    "# "+i.title+" — launch prompt","",
    "Catalog: "+String(i.group||"Personal")+" | "+String(i.source||"Your AI tool"),"",
    "This file contains a launch prompt, not a native skill or plugin package. It does not grant tool access or install a connector. The original provider feature may need to be installed or enabled separately.","",
    "## Prompt",String(i.prompt||""),"",
    "## If the original feature is unavailable",
    "Ask your AI to explain which capabilities are missing, clarify your goal and inputs, and offer a workflow it can perform with its available tools. Do not assume it can reproduce the original skill or access external services.",""
  ].join("\n");
  return {kind,name,markdown};
}
const crcTable=new Uint32Array(256);
for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=(c&1)?0xedb88320^(c>>>1):c>>>1;crcTable[n]=c>>>0}
function crc32(bytes){let c=0xffffffff;for(const b of bytes)c=(c>>>8)^crcTable[(c^b)&255];return (c^0xffffffff)>>>0}
function header(size){const bytes=new Uint8Array(size),view=new DataView(bytes.buffer);return {bytes,u16:(offset,value)=>view.setUint16(offset,value,true),u32:(offset,value)=>view.setUint32(offset,value,true)}}
function makeZip(name,files){
  const local=[],central=[];let offset=0,centralSize=0,count=0;
  for(const [path,body] of Object.entries(files)){
    const filename=encoder.encode(name+"/"+path),contents=encoder.encode(body),sum=crc32(contents),stamp=((2026-1980)<<9)|(12<<5)|16;
    const l=header(30);
    l.u32(0,0x04034b50);l.u16(4,20);l.u16(6,0x800);l.u16(12,stamp);l.u32(14,sum);l.u32(18,contents.length);l.u32(22,contents.length);l.u16(26,filename.length);
    local.push(l.bytes,filename,contents);
    const c=header(46);
    c.u32(0,0x02014b50);c.u16(4,20);c.u16(6,20);c.u16(8,0x800);c.u16(14,stamp);c.u32(16,sum);c.u32(20,contents.length);c.u32(24,contents.length);c.u16(28,filename.length);c.u32(42,offset);
    central.push(c.bytes,filename);centralSize+=46+filename.length;
    offset+=30+filename.length+contents.length;count++;
  }
  const end=header(22);end.u32(0,0x06054b50);end.u16(8,count);end.u16(10,count);end.u32(12,centralSize);end.u32(16,offset);
  return new Blob([...local,...central,end.bytes],{type:"application/zip"});
}
function download(blob,name){
  const url=URL.createObjectURL(blob),a=document.createElement("a");
  a.href=url;a.download=name;document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),30000);
}
function el(tag,cls,content){const e=document.createElement(tag);if(cls)e.className=cls;if(content!==undefined)e.textContent=content;return e}
function link(text,url){const a=el("a","",text);a.href=url;a.target="_blank";a.rel="noopener noreferrer";return a}
const dialog=el("dialog","skill-download-dialog");
dialog.id="skill-download-dialog";dialog.setAttribute("aria-labelledby","skill-download-title");
const heading=el("h2","","");heading.id="skill-download-title";
const distinction=el("p","download-kind");
const note=el("p","warning");
const sources=el("p","download-source");
const choices=el("div","download-choices");
const instructions=el("div","download-instructions");
const controls=el("div","dialog-buttons");
const close=el("button","outline","Close");close.type="button";close.onclick=()=>dialog.close();controls.append(close);
dialog.append(heading,distinction,note,sources,choices,instructions,controls);document.body.append(dialog);
function setupSteps(pkg){
  instructions.replaceChildren();
  const h=el("h3","","Use in your AI tool");
  const list=el("ol","");
  if(pkg.kind!=="prompt"){
    const c=el("li","");c.append(el("strong","","Claude: "),"If custom skills are enabled, upload the ZIP through the Plugins or Customize > Skills upload flow. ",link("Claude guide","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),".");
    const o=el("li","");o.append(el("strong","","ChatGPT: "),"If your Skills page supports uploads, use Add > Upload from your computer and review the skill. ",link("ChatGPT guide","https://help.openai.com/en/articles/20001066-skills-in-chatgpt"),".");
    const a=el("li","");a.append(el("strong","","Any AI chat: "),"Attach the Markdown file (if supported), or open it and paste the text. Then ask: “Follow this workflow for my next task. Ask me for the required inputs first.”");
    list.append(c,o,a);
  }else{
    const a=el("li","","Open the Markdown file and copy the launch prompt into your preferred AI chat.");
    const b=el("li","","Enable the original skill or plugin if your AI platform provides it; otherwise ask for a supported alternative.");
    list.append(a,b);
  }
  instructions.append(h,list,el("p","warning","Review downloads before enabling them. Tool availability, connectors, native skill support and permissions depend on your AI platform and account."));
}
function open(i){
  const p=makePackage(i);
  heading.textContent=i.title;
  distinction.textContent=sourceName(i)==="tagmango-vlcp"?"Portable skill for intake and learning packs; keep the installed ChatGPT skill for full ContentOps":p.kind==="original"?"Original public skill package":p.kind==="practice"?"Standalone practice edition":"Launch prompt only";
  note.textContent=p.kind==="original"?"The install-ready ZIP normalizes skill metadata for portability while preserving the complete instructions and references. You can also download the untouched source ZIP or Markdown for chat. Related skills and authorized integrations may need separate setup.":p.kind==="practice"?"A portable, independently adapted version of the catalog workflow for hands-on use. It does not include the original private skill, scripts, or integrations.":"This catalog entry is a shortcut, not a redistributable skill package. Download its launch prompt; provider-specific capabilities may require separate installation.";
  sources.replaceChildren();
  if(p.kind==="original")sources.append("Source: ",link("SuccessLabs skill repository",(sourceName(i)==="tagmango-vlcp"?"https://github.com/nbnayak88/learning-township/tree/main/ai-skill-lab/skills/tagmango-vlcp":data.source+"/tree/main/"+encodeURIComponent(sourceName(i)))),sourceName(i)==="tagmango-vlcp"?" · 2027 Week 1 edition":" · snapshot "+data.snapshot);
  choices.replaceChildren();
  if(p.files){
    const zip=el("button","solid","↓ Download Skill (.zip)");zip.type="button";zip.onclick=()=>download(makeZip(p.name,p.files),p.name+".zip");choices.append(zip);
  }
  const md=el("button","outline","↓ Download "+(p.kind==="prompt"?"Prompt":"Markdown")+" (.md)");md.type="button";md.onclick=()=>download(new Blob([p.markdown],{type:"text/markdown;charset=utf-8"}),p.name+(p.kind==="practice"?"-practice":p.kind==="prompt"?"-prompt":"")+".md");choices.append(md);
  if(p.originalFiles){
    const original=el("button","outline","↓ Original Source ZIP");original.type="button";original.onclick=()=>download(makeZip(p.name,p.originalFiles),p.name+"-original.zip");choices.append(original);
  }
  setupSteps(p);dialog.showModal();
}
function button(i){
  const holder=el("div","skill-download-row");
  const p=mode(i),label=p==="original"?"Download Skill":p==="practice"?"Download Practice Skill":"Download Prompt";
  const b=el("button","outline skill-download-button","↓ "+label);b.type="button";b.setAttribute("aria-label",label+": "+i.title);b.onclick=()=>open(i);
  const detail=el("span","skill-download-note",p==="original"?"Original · ZIP + Markdown":p==="practice"?"Adapted · ZIP + Markdown":"Shortcut · Markdown");
  holder.append(b,detail);return holder;
}
window.SLASkillDownloads={button};
})();
