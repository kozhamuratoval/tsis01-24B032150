// Usage: node tools/fill_kk.js src   (run after editing src/js/i18n.js)
// Fill the static HTML with Kazakh text so the page is readable even before/without JS.
const fs=require('fs');const vm=require('vm');
const dir=process.argv[2];
const ctx={window:{}};vm.runInNewContext(fs.readFileSync(dir+'/js/i18n.js','utf8'),ctx);
const kk=ctx.window.I18N.kk;let html=fs.readFileSync(dir+'/index.html','utf8');
html=html.replace(/(<(\w+)([^>]*?)data-i18n="(\w+)"([^>]*)>)([\s\S]*?)(<\/\2>)/g,(m,open,tag,a,key,b,inner,close)=>{
  if(!(key in kk)) throw new Error('missing '+key); return open+kk[key]+close;});
fs.writeFileSync(dir+'/index.html',html);console.log('ok');
