// Helpers for EffectCraft (After Effects-style scripting)
var INK='#0E0F14',PANEL='#FCFCFD',GRAPH='#5C5F6B',WARM='#F6F6FA',SIGNAL='#E5484D';
var SEMI='InstrumentSans-SemiBold',MED='InstrumentSans-Medium',REG='InstrumentSans-Regular',MONO='GeistMono-Medium';
var FPS=30, DUR=66;
function rgb(h){return [parseInt(h.substr(1,2),16)/255,parseInt(h.substr(3,2),16)/255,parseInt(h.substr(5,2),16)/255];}
var folders={};
function folder(n){ if(!folders[n]) folders[n]=app.project.items.addFolder(n); return folders[n]; }
function newComp(n,w,h,f,bg){ var c=app.project.items.addComp(n,w,h,1,DUR,FPS); if(f)c.parentFolder=folder(f); if(bg)c.bgColor=rgb(bg); return c; }
var imgs={};
function img(p){ if(!imgs[p]){ imgs[p]=app.project.importFile(new ImportOptions(new File('assets/png/'+p+'.png'))); imgs[p].parentFolder=folder('Artwork'); } return imgs[p]; }
function T(l,n){return l.property('ADBE Transform Group').property(n);}
function pos(l){return T(l,'ADBE Position');} function scl(l){return T(l,'ADBE Scale');} function rot(l){return T(l,'ADBE Rotate Z');} function opa(l){return T(l,'ADBE Opacity');} function anc(l){return T(l,'ADBE Anchor Point');}
// paste SVG markup as a native shape layer. vb=[x,y,w,h]; (px,py) is the pivot in SVG units, placed at (x,y) in the comp
var UID=0;
function svg(c,name,inner,vb,s,px,py,x,y){
  c.openInViewer(); var tmp='__new'+(UID++);
  __call('edit.pasteSvg',{name:tmp,svg:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="'+vb.join(' ')+'" width="'+vb[2]+'" height="'+vb[3]+'">'+inner+'</svg>'});
  var l=c.layer(tmp); l.name=name; if(l.index>1) l.moveToBeginning();
  anc(l).setValue([px-vb[0],py-vb[1]]); pos(l).setValue([x,y]); scl(l).setValue([s*100,s*100]); return l;
}
function rr(c,name,w,h,r,fill,x,y,stroke,sw){ sw=sw||0;
  return svg(c,name,'<rect x="'+sw/2+'" y="'+sw/2+'" width="'+(w-sw)+'" height="'+(h-sw)+'" rx="'+r+'" fill="'+fill+'"'+(stroke?' stroke="'+stroke+'" stroke-width="'+sw+'"':'')+'/>',[0,0,w,h],1,w/2,h/2,x,y); }
function txt(c,s,font,size,col,x,y,just,track,lead){
  var l=c.layers.addText(s),p=l.property('Source Text'),d=p.value; d.font=font;d.fontSize=size;d.applyFill=true;d.fillColor=rgb(col);d.tracking=track===undefined?(font==SEMI?-55:font==MED?-20:0):track;d.leading=lead||size*1.0;
  d.justification=just=='c'?ParagraphJustification.CENTER_JUSTIFY:just=='r'?ParagraphJustification.RIGHT_JUSTIFY:ParagraphJustification.LEFT_JUSTIFY; p.setValue(d); pos(l).setValue([x,y]); return l; }
function put(c,item,x,y,s){ var l=c.layers.add(item); pos(l).setValue([x,y]); if(s!==undefined) scl(l).setValue([s,s]); return l; }
function shadow(l,op,dist,soft){ var e=l.property('ADBE Effect Parade').addProperty('ADBE Drop Shadow'); e.property('Opacity').setValue(op);e.property('Direction').setValue(180);e.property('Distance').setValue(dist);e.property('Softness').setValue(soft); return l; }
// keyframes: [[time,value],...]; inf = how soft the arrival is
function key(p,ks,inI,outI){ var i; for(i=0;i<ks.length;i++) p.setValueAtTime(ks[i][0],ks[i][1]);
  var n=(p.matchName=='ADBE Scale'||p.matchName=='ADBE Anchor Point X')?ks[0][1].length:1,a=[],b=[]; if(p.matchName=='ADBE Scale') n=p.value.length;
  for(i=0;i<n;i++){a.push(new KeyframeEase(0,inI||82));b.push(new KeyframeEase(0,outI||18));}
  for(i=1;i<=p.numKeys;i++) p.setTemporalEaseAtKey(i,a,b); return p; }
function parentAll(c,nul,ls){ for(var i=0;i<ls.length;i++) ls[i].parent=nul; }
