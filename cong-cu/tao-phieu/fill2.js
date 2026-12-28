process.chdir(__dirname);const fs=require('fs');
const PL=require('pdf-lib');const {PDFDocument,rgb,PDFName,PDFHexString,TextAlignment}=PL;
const {vnFont}=require('./vnfont.js');
const OP=JSON.parse(fs.readFileSync('./opts.json')),INK=rgb(.09,.09,.3),LIB=fs.readFileSync('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf');
(async()=>{for(const n of fs.readdirSync('./n').filter(f=>f.endsWith('.json')).map(f=>f.slice(0,-5))){
const b='./n/'+n,d=await PDFDocument.load(fs.readFileSync(b+'.pdf'));d.registerFontkit(require('@pdf-lib/fontkit'));const F=await d.embedFont(LIB,{subset:false}),form=d.getForm(),D=d.context,H={},CO=[],RG=[];
const tip=(f,s)=>f.acroField.dict.set(PDFName.of('TU'),PDFHexString.fromText(s)),js=(f,key,c)=>{const o=f.acroField.dict;let aa=o.lookup(PDFName.of('AA'));if(!aa){aa=D.obj({});o.set(PDFName.of('AA'),aa)}aa.set(PDFName.of(key),D.obj({S:'JavaScript',JS:PDFHexString.fromText(c)}))};
for(const r of JSON.parse(fs.readFileSync(b+'.json'))){const pg=d.getPage(r.p),s=.75,o={x:r.x*s,y:pg.getHeight()-(r.y+r.h)*s+.9,width:r.w*s,height:r.h*s-1.2,borderWidth:0,backgroundColor:undefined,borderColor:undefined};
 if(r.c&&r.c.startsWith('tt_')){RG.push([pg,r,o]);continue}
 if(r.c){const f=form.createCheckBox(r.c);f.addToPage(pg,{...o,x:o.x+.6,y:o.y-.3,width:o.width-1.2,textColor:rgb(.1,.05,.15)});tip(f,r.t);continue}
 Object.assign(o,{font:F,textColor:INK});let f=H[r.f];if(f){f.addToPage(pg,o);continue}
 if(r.o){f=form.createDropdown(r.f);f.addOptions(OP[r.o]);f.enableEditing()}else{f=form.createTextField(r.f);if(r.m)f.enableMultiline()}
 H[r.f]=f;f.addToPage(pg,o);tip(f,r.t);
 if(r.n){f.setAlignment(TextAlignment.Center);f.setMaxLength(5);js(f,'V','var v=String(event.value).replace(",",".");if(v!=""){if(isNaN(Number(v))||Number(v)<0||Number(v)>'+r.n+'){app.alert("Nhập số từ 0 đến '+r.n+'.");event.rc=false}else event.value=v}')}}
const SUM=(t,a)=>{if(!H[t]||!H[a[0]])return;js(H[t],'C',`var n=${JSON.stringify(a)},s=0,k=0;for(var i=0;i<n.length;i++){var v=this.getField(n[i]).value;if(v!==""&&v!==null){s+=Number(String(v).replace(",","."));k++}}event.value=k?s:"";`);CO.push(H[t].ref)};
SUM('b_tong',['b_speaking','b_written']);SUM('f_tong',['f_speaking','f_written']);SUM('speaking',['sp_ta','sp_flu_cc','sp_voc_pro','sp_gra']);SUM('writing',['wr_ta','wr_cc','wr_voc','wr_gra']);SUM('tong_diem',['speaking','listening','reading','writing','grammar']);
if(H.band_tong){js(H.band_tong,'C','var n=["band_listening","band_reading","band_writing","band_speaking"],s=0,k=0;for(var i=0;i<4;i++){var v=this.getField(n[i]).value;if(v!==""&&v!==null){s+=Number(String(v).replace(",","."));k++}}event.value=k==4?(Math.floor(s/4*2+0.5)/2).toFixed(1):"";');CO.push(H.band_tong.ref)}
const KQ={KIDS:['b_tong','a_speaking'],TEENS_2A:['f_tong'],TEENS_2B:['tong_diem'],IELTS:['band_tong']}[Object.keys({KIDS:1,TEENS_2A:1,TEENS_2B:1,IELTS:1}).find(k=>n.startsWith(k))];
if(H.ket_qua&&KQ){js(H.ket_qua,'C',`var n=${JSON.stringify(KQ)},m={b_tong:'/60',a_speaking:'/30',f_tong:'/60',tong_diem:'/100',band_tong:' (band)'},o='';for(var i=0;i<n.length;i++){var v=this.getField(n[i]).value;if(o==''&&v!==''&&v!==null)o=v+m[n[i]]}event.value=o;`);CO.push(H.ket_qua.ref)}
if(H.cap_do){const L=H.lop_dx_1?['lop_dx_1']:H.f_lop_1?['f_lop_1']:['b_lop_1','a_lop_1'];js(H.cap_do,'C',`var n=${JSON.stringify(L)},o='';for(var i=0;i<n.length;i++){var v=this.getField(n[i]).value;if(o==''&&v&&v!=' ')o=v}event.value=o;`);CO.push(H.cap_do.ref)}
vnFont(d,form);const fo=form.acroForm.dict.lookup(PDFName.of('DR')).lookup(PDFName.of('Font'));fo.set(PDFName.of('LiberationSans'),fo.get(PDFName.of('Wingdings')));
for(const f of form.getFields()){if(f.constructor.name=='PDFCheckBox')continue;for(const w of f.acroField.getWidgets()){const R=w.dict.lookup(PDFName.of('AP'))?.lookup(PDFName.of('N'))?.dict?.lookup(PDFName.of('Resources'))?.lookup(PDFName.of('Font'));if(R)R.set(PDFName.of('LiberationSans'),R.get(PDFName.of('Wingdings')))}}
if(RG.length){const g=form.createRadioGroup('tinh_trang');RG.forEach(([pg,r,o])=>g.addOptionToPage(r.c=='tt_da_chot'?'DA_CHOT':'CHUA_CHOT',pg,{x:o.x+2.2,y:o.y+1.6,width:o.width-4.4,height:o.width-4.4,borderWidth:0,backgroundColor:rgb(1,1,1),borderColor:rgb(1,1,1),textColor:rgb(0,0,0)}));tip(g,'Chọn một: Chưa chốt lớp hoặc Đã chốt lớp')}
if(CO.length)form.acroForm.dict.set(PDFName.of('CO'),D.obj(CO));d.setTitle('MTEC · '+n.replace(/_/g,' '));
const by=await d.save({updateFieldAppearances:false});fs.writeFileSync('./n/out_'+n+'.pdf',by);
const q=await PDFDocument.load(by);q.registerFontkit(require('@pdf-lib/fontkit'));const G=await q.embedFont(LIB);
for(const f of q.getForm().getFields()){const c=f.constructor.name,m=f.getName();if(c=='PDFCheckBox')f.check();else if(c=='PDFRadioGroup')f.select('DA_CHOT');else if(c=='PDFDropdown')f.select(f.getOptions()[1]);else f.setText(/nhan_xet|nx_/.test(m)?'Phản xạ nhanh, phát âm rõ. Cần luyện thêm câu ghép.':f.getMaxLength()?'4.5':m=='ma_case'?'(tự cấp)':m=='ho_ten'?'Nguyễn Thị Ví Dụ':'Chữ thử')}
q.getForm().updateFieldAppearances(G);fs.writeFileSync('./n/thu_'+n+'.pdf',await q.save({updateFieldAppearances:false}));
}})().catch(e=>{console.error(e);process.exit(1)})