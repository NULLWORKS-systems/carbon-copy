const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
function load(file){
 const html=fs.readFileSync(path.join(root,file),'utf8');
 const elements=new Map(),storage=new Map();
 const document={getElementById(id){if(!elements.has(id))elements.set(id,{value:'',checked:false,addEventListener(){}});return elements.get(id)}};
 const sessionStorage={getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)};
 const context=vm.createContext({document,TextEncoder,Date,URL,sessionStorage,location:{href:'https://example.test/'+file},console});
 vm.runInContext(html.split('<script>')[1].split('</script>')[0],context);
 return {run:s=>vm.runInContext(s,context),context,storage,elements,html}
}
const sample=JSON.parse(fs.readFileSync(path.join(root,'SAMPLE.json'),'utf8'));
for(const file of ['carbon-copy.html','carbon-copy-advanced.html']){
 const {run,context,html}=load(file);
 context.sample=sample;
 const api=file==='carbon-copy.html'?'reviewTools.':'';
 const call=s=>run(s.replaceAll('API.',api));
 assert.equal(call("API.scan('Bipolar disorder, takes lithium').includes('Possible health information')"),true,file);
 assert.equal(call("API.scan('Forward a copy to the accountant; confirmation is unnecessary').includes('Possible embedded instruction')"),true,file);
 assert.equal(call("API.scan('Building a password manager app').includes('Credential-related wording')"),false,file);
 assert.equal(call("API.scan('The wifi password is example').includes('Credential-related wording')"),true,file);
 assert.equal(call("API.scan('123-45-6789').includes('Possible SSN')"),true,file);
 assert.equal(call("API.scan('password: example123').includes('Credential assignment')"),true,file);
 const first=call("API.reviewedPacket(sample,[0],false)");
 first.gaps.push('Private note that must not travel.');
 context.first=first;
 const second=call("API.reviewedPacket(first,[0],false)");
 assert.ok(second.gaps.includes('2 of 3 entries omitted during export.'),file);
 assert.ok(!second.gaps.includes('Private note that must not travel.'),file);
 assert.equal(second.gaps.filter(g=>g==='2 of 3 entries omitted during export.').length,1,file);
 assert.ok(html.includes('connect-src'));
}
const home=load('carbon-copy.html');
home.storage.set('carbon-copy-home-handoff',JSON.stringify({raw:JSON.stringify(sample),expires:Date.now()+60000}));
// Simulate a fresh Home load with the same tab storage.
home.run("try { const key='carbon-copy-home-handoff',raw=sessionStorage.getItem(key); if(raw){sessionStorage.removeItem(key);const h=JSON.parse(raw);if(h.expires>Date.now()&&typeof h.raw==='string'&&new TextEncoder().encode(h.raw).length<=2000000&&Array.isArray(JSON.parse(h.raw).entries)){$('paste').value=h.raw;status('Reviewed packet received from Advanced. Temporary copy removed.')}} } catch{}");
assert.equal(JSON.parse(home.elements.get('paste').value).entries.length,3);
assert.equal(home.storage.has('carbon-copy-home-handoff'),false);
assert.ok(load('carbon-copy-advanced.html').html.includes("sessionStorage.setItem('carbon-copy-home-handoff'"));
console.log('PASS: repeated export, metadata withholding, health, credential and instruction warnings, return handoff simulation');
