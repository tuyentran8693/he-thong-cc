const {decodePDFRawStream,PDFDocument,rgb,PDFName,PDFString,PDFHexString,TextAlignment}=require('pdf-lib');const fs=require('fs');
const FONT=fs.readFileSync('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf');
const INK=rgb(.09,.09,.3),TINT=rgb(.965,.94,.98),ABC=(n,l)=>l.split('').map(x=>n+' '+x);
const J=JSON.parse(fs.readFileSync('tai-nguyen/vn.json'));
function vnFont(d,form){const D=d.context,ff=D.register(D.flateStream(fs.readFileSync('tai-nguyen/vn.ttf'),{Length1:fs.statSync('tai-nguyen/vn.ttf').size}));
 const fd=D.register(D.obj({Type:'FontDescriptor',FontName:'LiberationSans',Flags:32,FontBBox:J.bbox,ItalicAngle:0,Ascent:J.asc,Descent:J.desc,CapHeight:729,StemV:80,FontFile2:ff}));
 const diff=[];Object.keys(J.D).map(Number).sort((a,b)=>a-b).forEach(c=>diff.push(c,J.D[c]));
 const hx=(n,w)=>n.toString(16).toUpperCase().padStart(w,'0'),E=Object.entries(J.M);let cm='/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CMapName /VN def /CMapType 2 def 1 begincodespacerange <00> <FF> endcodespacerange\n';
 for(let i=0;i<E.length;i+=90){const e=E.slice(i,i+90);cm+=e.length+' beginbfchar\n'+e.map(([c,k])=>`<${hx(k,2)}> <${hx(c.charCodeAt(0),4)}>`).join('\n')+'\nendbfchar\n'}
 cm+='endcmap end end';
 const enc=D.register(D.obj({Type:'Encoding',BaseEncoding:'WinAnsiEncoding',Differences:diff}));
 const fr=D.register(D.obj({Type:'Font',Subtype:'TrueType',BaseFont:'LiberationSans',FirstChar:0,LastChar:255,Widths:J.W,FontDescriptor:fd,Encoding:enc,ToUnicode:D.register(D.flateStream(cm))}));
 let dr=form.acroForm.dict.lookup(PDFName.of('DR'));if(!dr){dr=D.obj({});form.acroForm.dict.set(PDFName.of('DR'),dr)}
 let fo=dr.lookup(PDFName.of('Font'));if(!fo){fo=D.obj({});dr.set(PDFName.of('Font'),fo)}fo.set(PDFName.of('Wingdings'),fr);
 for(const f of form.getFields()){if(f.constructor.name=='PDFCheckBox')continue;const sz=f.getName()=='email'?7.5:f.getName()=='truong_lop'?8.5:f.constructor.name=='PDFDropdown'?10:f.getMaxLength()||f.isMultiline()?9:9.5;
  const da=PDFString.of(`/Wingdings ${sz} Tf 0.09 0.09 0.3 rg`);f.acroField.dict.set(PDFName.of('DA'),da);
  for(const w of f.acroField.getWidgets()){w.dict.set(PDFName.of('DA'),da);const n=w.dict.lookup(PDFName.of('AP'))?.lookup(PDFName.of('N'));const r=n?.dict?.lookup(PDFName.of('Resources'));if(r)r.set(PDFName.of('Font'),D.obj({Wingdings:fr}))}}
}
module.exports={vnFont};
