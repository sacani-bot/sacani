// Partes comuns dos cadernos em PDF da aula (aluno e professor).
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process'),{pathToFileURL}=require('url');
const F=pathToFileURL(path.join(__dirname,'..','fonts')).href;
const css=rodape=>`@font-face{font-family:STIXM;src:url(${F}/stix-two-math-math-400-normal.woff2)}@font-face{font-family:SS4;font-style:normal;font-weight:200 900;src:url(${F}/source-serif-4-latin-wght-normal.woff2)}@font-face{font-family:SS4;font-style:italic;font-weight:200 900;src:url(${F}/source-serif-4-latin-wght-italic.woff2)}@page{size:A4;margin:22mm 20mm 22mm 22mm;@bottom-right{content:counter(page);font:9pt Inter;color:#7a4a12}@bottom-left{content:"${rodape}";font:8pt Inter;color:#8a8078}}
@page capa{margin:0;@bottom-right{content:""}@bottom-left{content:""}}
*{box-sizing:border-box}body{margin:0;font:10.4pt/1.55 SS4,'Liberation Serif',Georgia,serif;color:#1d1815;hyphens:auto}
.capa{page:capa;width:210mm;height:296mm;background:#0b0706;color:#fff;position:relative;overflow:hidden;break-after:page}
.capa img{position:absolute;right:-48mm;top:60mm;width:245mm}.capa h1{all:unset;position:absolute;left:20mm;top:24mm;width:150mm;font:800 44pt/1.02 'Inter Display',Inter}.capa p{position:absolute;left:20mm;font:12pt/1.45 Inter;width:150mm;margin:0}
section{break-before:page}h1,h2,h3,h4{font-family:'Inter Display',Inter;hyphens:none;break-after:avoid;line-height:1.18}
h1{font-size:28pt;font-weight:800;margin:0 0 7mm;color:#1d1815}.num{font:800 60pt/1 'Inter Display';color:#e07a12;display:block;margin:0 0 3mm}
h2{font-size:15.5pt;margin:8mm 0 2.5mm;color:#a8480c}h3{font-size:12pt;margin:5mm 0 1.5mm}h4{font-size:10.5pt;margin:0 0 2mm}
p{margin:0 0 2.8mm;text-align:justify;orphans:3;widows:3}.abre{font-size:12.5pt;line-height:1.5;color:#54443a;text-align:left}
figure{margin:5mm 0;break-inside:avoid;text-align:center}figure img{max-width:100%;max-height:98mm;border-radius:1mm}figcaption{font:8.6pt/1.45 Inter;color:#54443a;text-align:left;margin-top:2mm}figcaption i{color:#8a8078;font-style:normal}
.eq{margin:4mm 0;padding:3mm;background:#fbf3e6;break-inside:avoid;overflow:hidden}math{font-size:12.5pt;font-family:STIXM,'STIX Two Math','DejaVu Math TeX Gyre',serif}
.obj,.conta,.alerta,.debate,.sintese{padding:4.5mm 5.5mm;margin:5mm 0;font-size:10pt;break-inside:avoid;border-radius:1.5mm}.conta{break-inside:auto}
.obj{background:#f6efe4}.conta{background:#eef4f7}.alerta{background:#fde9df}.debate{background:#f1edf6}.sintese{background:#1d1510;color:#fbeedb}.sintese h4{color:#ffb238}
ul,ol{margin:0 0 3mm;padding-left:6mm}li{margin-bottom:1.4mm}.exerc li{margin-bottom:3.5mm}
table{border-collapse:collapse;width:100%;font:8.8pt/1.4 Inter;margin:4mm 0;}tr{break-inside:avoid}caption{font-weight:600;text-align:left;padding-bottom:2mm;break-after:avoid}th{text-align:left;background:#2a1d14;color:#ffe2b0;padding:2mm}td{padding:1.8mm 2mm;border-bottom:.25mm solid #ddd0bd;vertical-align:top}
.notas{break-inside:avoid;height:96mm;margin:6mm 0;background:repeating-linear-gradient(#fff 0 8.7mm,#cfc4b4 8.7mm 9mm)}.notas h4{background:#fff}
.refs{font-size:9.6pt}dt{font:700 10pt Inter;margin-top:2.5mm;break-after:avoid;color:#a8480c}dd{margin:0;font-size:10pt}
.toc div{display:flex;font:10.5pt/1.3 Inter;padding:2.1mm 0;border-bottom:.2mm solid #e6dccb}.toc b{width:14mm;color:#e07a12}.toc span{flex:1}a{color:inherit;text-decoration:none}table.curta{break-inside:avoid}sup,sub{line-height:0;font-size:.72em}`;
const SUP='⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺',SUB='₀₁₂₃₄₅₆₇₈₉';const ss=h=>h.split(/(<math[\s\S]*?<\/math>|<[^>]+>)/).map(t=>t.startsWith('<')?t:t.replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+/g,m=>'<sup>'+[...m].map(c=>'0123456789−+'[SUP.indexOf(c)]).join('')+'</sup>').replace(/[₀₁₂₃₄₅₆₇₈₉]+/g,m=>'<sub>'+[...m].map(c=>SUB.indexOf(c)).join('')+'</sub>')).join('');

const pasta=()=>{if(!process.argv[2]){console.error('uso: node '+path.basename(process.argv[1])+' <pasta de trabalho da aula>');process.exit(1)}return path.resolve(process.argv[2])+'/'};
const paginas=pdf=>execFileSync('pdftotext',['-layout',pdf,'-'],{maxBuffer:1e9,stdio:['ignore','pipe','ignore']}).toString().split('\f');
const total=pdf=>(execFileSync('pdfinfo',[pdf]).toString().match(/Pages:\s+(\d+)/)||[])[1];
const nz=s=>s.replace(/<[^>]+>/g,'').replace(/&amp;/g,'&').replace(/\s+/g,'');
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const dois=n=>String(n).padStart(2,'0');
module.exports={fs,css,ss,pasta,paginas,total,nz,esc,dois,ajusta:require('./parenteses.js')};
