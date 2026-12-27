// ===== SaaS launch video: ten scenes cut to the beat. Words and shapes here, brand in brand.js =====
var BAR=240/TM.bpm, S0={}, ORDER=['hook','meet','list','ask','yes','work','flow','calm','all','end'];
for(var o=0;o<10;o++) S0[ORDER[o]]=TM.bars[ORDER[o]]*BAR; S0.fin=TM.total;
var CUE=TM.cue, BT=BAR/4;
function by(n){for(var i=1;i<=app.project.numItems;i++) if(app.project.item(i).name==n) return app.project.item(i); throw new Error('no comp '+n);}
var SC='Scenes', meas=newComp('_measure',200,200,SC);
function edge(s,font,size){ var l=txt(meas,s,font,size,INK,0,0,'l'),r=l.sourceRectAtTime(0,false); l.remove(); return r.left+r.width; }
function pop(l,t,s,ov){ ov=ov||1.09; key(scl(l),[[t,[0,0]],[t+0.2,[s*ov,s*ov]],[t+0.42,[s,s]]],70,25); return l; }
function rise(l,t,dy,d){ var p=pos(l).value; key(pos(l),[[t,[p[0],p[1]+dy]],[t+(d||0.6),[p[0],p[1]]]],88,12); key(opa(l),[[t,0],[t+0.18,100]],50,30); return l; }
function out(l,t,dy){ var p=pos(l).valueAtTime(t,false); pos(l).setValueAtTime(t,p); pos(l).setValueAtTime(t+0.3,[p[0],p[1]+dy]); opa(l).setValueAtTime(t,100); opa(l).setValueAtTime(t+0.24,0); }
// headline where each word rises on its own; lines is an array of strings, returns word layers
function words(c,lines,size,x,y,just,t0,stag,col,font,mode){ font=font||SEMI; var L=[],n=0;
  for(var i=0;i<lines.length;i++){ var gap=font==SEMI?size*0.05:0,full=edge(lines[i],font,size)+gap*(lines[i].split(' ').length-1),x0=just=='c'?x-full/2:x,ws=lines[i].split(' '),pre='';
    for(var w=0;w<ws.length;w++){ pre+=(w?' ':'')+ws[w]; var we=edge(ws[w],font,size),wx=x0+edge(pre,font,size)-we+gap*w; var l=txt(c,ws[w],font,size,col||INK,wx,y+i*size*1.0,'l'); l.name=ws[w]; var t=t0+n*stag;
      if(mode=='slam'){ var py=y+i*size-size*0.35; anc(l).setValue([we/2,-size*0.35]); pos(l).setValue([wx+we/2,py]); key(scl(l),[[t,[165,165]],[t+0.22,[97,97]],[t+0.36,[100,100]]],80,20); key(opa(l),[[t,0],[t+0.07,100]],40,30); }
      else rise(l,t,size*0.75,0.62); l.motionBlur=true; L.push(l); n++; } }
  return L; }
function bg(c,col){ var l=c.layers.addSolid(rgb(col),'Background',1920,1080,1,DUR); l.moveToEnd(); return l; }
function trim(l,t0,t1){ var g=l.property('ADBE Root Vectors Group').addProperty('ADBE Vector Filter - Trim').property('ADBE Vector Trim End'); g.setValueAtTime(t0,0); g.setValueAtTime(t1,100); return l; }
function scene(n){ var c=newComp('Scene '+n,1920,1080,SC,PANEL); c.motionBlur=true; return c; }
var B=BRAND, C6=B.colors;
function mark(c,x,y,s,col,ink){ var b=rr(c,'Mark',200,200,58,col||B.main,x,y); scl(b).setValue([s,s]); var t=txt(c,B.initial,SEMI,130,ink||'#FFFFFF',0,0,'l',0),r=t.sourceRectAtTime(0,false); anc(t).setValue([r.left+r.width/2,r.top+r.height/2]); pos(t).setValue([x,y]); scl(t).setValue([s,s]); return [b,t]; }
function lockup(c,x,y,s,col,t){ var w=edge(B.name,SEMI,150)*s/100, m=200*s/100, g=36*s/100, x0=x-(m+g+w)/2, L=mark(c,x0+m/2,y,s), n=txt(c,B.name,SEMI,150*s/100,col,x0+m+g,y+52*s/100,'l'); if(t!==undefined){ pop(L[0],t,s,1.12); pop(L[1],t+0.05,s,1.12); rise(n,t+0.12,60); } }
// soft drifting colour shapes behind a scene: [colour,x,y,size]
function blobs(c,list){ for(var i=0;i<list.length;i++){ var q=list[i],l=svg(c,'Blob '+i,'<path d="M400 40C590 20 770 190 760 400C750 610 600 770 400 760C190 750 30 600 40 400C50 190 210 60 400 40Z" fill="'+q[0]+'"/>',[0,0,800,800],1,400,400,q[1],q[2]); l.moveToEnd(); key(scl(l),[[0,[0,0]],[0.7+i*0.08,[q[3],q[3]]]],85,15); rot(l).expression='time*'+(i%2?-9:7); pos(l).expression='value+[Math.sin(time*0.7+'+i+')*18,Math.cos(time*0.6+'+i*2+')*14]'; } }
function card(c,n,w,h,x,y,line){ var l=rr(c,n,w,h,40,'#FFFFFF',x,y,line,line?3:0); shadow(l,13,12,42); return l; }
function icon(c,k,x,y,s,col){ var P={plug:'<path d="M50 40V80M90 40V80M34 80H106V104A36 36 0 0 1 34 104ZM70 140V170" />',list:'<path d="M36 60L48 72L70 46M36 118L48 130L70 104M88 60H120M88 118H120"/>',up:'<path d="M70 150V46M34 82L70 46L106 82"/>'}[k]; return svg(c,'Icon '+k,'<g fill="none" stroke="'+(col||'#FFFFFF')+'" stroke-width="12" stroke-linecap="round" stroke-linejoin="round">'+P+'</g>',[0,20,140,170],s,70,k=='list'?88:104,x,y); }
var c,l,i,t,W;

// 1 HOOK: the old way, struck out, then the new way
c=scene('01 Hook'); bg(c,PANEL);
W=words(c,['Stop juggling.'],270,960,630,'c',-0.12,BT,INK,SEMI,'slam');
l=trim(svg(c,'Strike','<path d="M8 20Q400 4 1080 14" fill="none" stroke="'+SIGNAL+'" stroke-width="24" stroke-linecap="round"/>',[0,0,1090,36],1,545,18,1255,560),BT*1.9,BT*1.9+0.22);
t=CUE.start; for(i=0;i<3;i++){ l=svg(c,'Burst '+i,'<circle cx="1200" cy="1200" r="1190" fill="'+[C6[1],C6[3],B.soft][i]+'"/>',[0,0,2400,2400],1,1200,1200,960,800); key(scl(l),[[t-0.12+i*0.07,[0,0]],[t+0.34+i*0.07,[104,104]]],75,30); }
W=words(c,['Start shipping.'],250,960,480,'c',t+0.04,BT*0.9,INK,SEMI,'slam');
for(i=0;i<5;i++){ l=rr(c,'Step '+i,150,150,44,C6[i],560+i*200,800); pop(l,t+0.35+i*0.08,100,1.15); pos(l).expression='value+[0,Math.sin(time*5-'+i+'*0.8)*16]'; }

// 2 MEET: logo and one-line promise
c=scene('02 Meet'); blobs(c,[[C6[4],250,900,90],[C6[1],1700,880,105],[C6[3],1560,190,48],[C6[5],330,200,55],[C6[2],960,1130,100]]); bg(c,B.soft);
lockup(c,960,420,125,INK,0.12); words(c,[B.tagline],74,960,660,'c',1.05,0.08,INK,MED);

// 3 LIST: three words on her voice, feature rows on the beat
c=scene('03 List'); bg(c,PANEL); rr(c,'Soft panel',1000,1300,80,B.soft,1390,640);
words(c,['Everything you need.'],64,130,250,'l',0.2,0.08,GRAPH,MED);
words(c,['Fast.'],168,122,470,'l',S3[0],0.1); words(c,['Simple.'],168,122,640,'l',S3[1],0.1); words(c,['Calm.'],168,122,810,'l',S3[2],0.1);
var FEAT=[['Inbox','Every message in one list'],['Tasks','Know what to do next'],['Files','Find anything in seconds'],['Calendar','Plan the week together'],['Reports','See how it is going'],['Automations','Let the routine run itself']];
for(i=0;i<6;i++){ var rc=newComp('Row '+FEAT[i][0],1100,190,'Rows'); shadow(rr(rc,'Card',1040,144,40,'#FFFFFF',550,90),13,8,30); rr(rc,'Tile',92,92,28,C6[i],112,90); svg(rc,'Dot','<circle cx="20" cy="20" r="16" fill="#fff"/>',[0,0,40,40],1,20,20,112,90); txt(rc,FEAT[i][0],SEMI,38,INK,190,80,'l',-25); txt(rc,FEAT[i][1],REG,32,GRAPH,190,124,'l',-10);
  l=put(c,rc,1390+(i%2?14:-14),125+i*168,84); var p0=pos(l).value; key(pos(l),[[0.25+i*BT*0.5,[p0[0]+760,p0[1]]],[0.8+i*BT*0.5,p0]],88,12); key(rot(l),[[0.25+i*BT*0.5,9],[0.85+i*BT*0.5,0]],85,15); l.motionBlur=true; }

// 4 ASK: question and answer
c=scene('04 Ask'); bg(c,B.warm); words(c,['Just ask.'],210,960,330,'c',0.15,BT*0.6,INK,SEMI,'slam');
function bubble(s,me,y,t){ var bc=newComp('Bubble '+s.substr(0,12),1300,190,'Rows'),x=txt(bc,s,REG,46,me?'#FFFFFF':INK,0,111,'l',-12),w=x.sourceRectAtTime(0,false).width+92,b=rr(bc,'Bubble',w,116,44,me?INK:'#FFFFFF',650,95); shadow(b,me?0:12,6,24); b.moveToEnd(); pos(x).setValue([650-w/2+46,111]); return pop(put(c,bc,960+(me?190:-150),y,100),t,100,1.06); }
bubble('How are sales this week?',true,560,1.0); bubble('Up on last week. The full report is ready.',false,730,1.0+BT*2.4);
for(i=0;i<3;i++) trim(svg(c,'Tick '+i,'<path d="M8 26L24 42L58 8" fill="none" stroke="'+B.go+'" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',[0,0,66,50],1.5,33,25,820+i*140,930),2.9+i*BT*0.5,3.1+i*BT*0.5);

// 5 YES: the approval click
c=scene('05 Your OK'); bg(c,PANEL); words(c,['Nothing goes','without you.'],124,122,520,'l',0.15,0.12); t=CUE.click;
var ac=newComp('Approval card',1000,560,'Rows'); card(ac,'Card',900,460,500,270); txt(ac,'Review',SEMI,34,B.main,98,118,'l',-20); txt(ac,'Publish the new page?',SEMI,54,INK,98,186,'l',-35); txt(ac,'All checks passed. It goes live right away.',REG,33,GRAPH,98,244,'l',-8); rr(ac,'OK button',396,100,30,INK,298,410); txt(ac,'OK',SEMI,40,'#FFFFFF',298,424,'c',-15); rr(ac,'Later button',396,100,30,'#FFFFFF',702,410,'#DCDCE4',3); txt(ac,'Later',SEMI,38,INK,702,423,'c',-15);
l=put(c,ac,1400,560,100); key(scl(l),[[0.1,[80,80]],[0.7,[100,100]],[t,[100,100]],[t+0.08,[96,96]],[t+0.3,[100,100]]],75,20); key(opa(l),[[0.1,0],[0.3,100]],50,30); key(rot(l),[[0.1,-7],[0.8,0]],88,12);
l=rr(c,'Pressed',396,100,30,B.go,1198,690); key(opa(l),[[t+0.02,0],[t+0.12,100]],50,40); l=txt(c,'Live',SEMI,40,'#FFFFFF',1198,704,'c',-15); key(opa(l),[[t+0.05,0],[t+0.15,100]],50,40);
l=svg(c,'Ring','<circle cx="150" cy="150" r="140" fill="none" stroke="'+B.go+'" stroke-width="12"/>',[0,0,300,300],1,150,150,1198,690); key(scl(l),[[t,[0,0]],[t+0.6,[240,240]]],80,15); key(opa(l),[[t,90],[t+0.6,0]],40,20);
l=svg(c,'Cursor','<path d="M6 4L6 74L24 58L36 86L50 80L38 53L62 52Z" fill="#0B0B0C" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>',[0,0,70,92],1.15,6,4,1800,1150); key(pos(l),[[t-1.4,[1800,1150]],[t-0.1,[1222,712]]],85,20); key(scl(l),[[t-0.1,[115,115]],[t,[94,94]],[t+0.2,[115,115]]],60,30);

// 6 WORK: three steps
c=scene('06 Three steps'); bg(c,PANEL); var ST3=[['plug','Connect it',C6[0]],['list','Plan it',C6[1]],['up','Launch it',C6[2]]];
for(i=0;i<3;i++){ var X=400+i*560; if(i) trim(svg(c,'Link '+i,'<path d="M4 10H226" fill="none" stroke="#C9CAD6" stroke-width="8" stroke-dasharray="1 20" stroke-linecap="round"/>',[0,0,230,20],1,115,10,X-280,380),S6[i]-0.35,S6[i]+0.05);
  pop(rr(c,'Tile '+i,280,280,84,ST3[i][2],X,380),S6[i],100,1.12); l=icon(c,ST3[i][0],X,380,1.15); pop(l,S6[i]+0.06,115,1.12); l=txt(c,ST3[i][1],SEMI,62,INK,X,640,'c',-35); rise(l,S6[i]+0.1,40); }
words(c,['Get your whole day back.'],140,960,890,'c',S6[3],0.13);

// 7 FLOW: from idea to live
c=scene('07 Flow'); bg(c,PANEL); var dots=''; for(var gx=0;gx<48;gx++) for(var gy=0;gy<14;gy++) dots+='<circle cx="'+(gx*40+20)+'" cy="'+(gy*40+20)+'" r="2" fill="#DADBE4"/>'; svg(c,'Dots',dots,[0,0,1920,560],1,960,280,960,770);
words(c,['From idea','to live.'],150,120,220,'l',0.1,0.1); mark(c,1690,235,120);
var fl=[['Idea',210,INK,0.55],['Plan',585,C6[0],S7[0]],['Build',960,C6[1],S7[1]],['Check',1335,C6[4],S7[2]],['Live',1710,B.go,S7[3]]];
for(i=0;i<5;i++){ var f=fl[i]; if(i) trim(svg(c,'Wire '+i,'<path d="M4 10H112" fill="none" stroke="'+f[2]+'" stroke-width="8" stroke-linecap="round"/>',[0,0,116,20],1,58,10,f[1]-187,770),f[3]-0.2,f[3]); pop(rr(c,f[0],250,190,48,i==0?'#FFFFFF':f[2],f[1],770,i==0?INK:undefined,4),f[3],100,1.1); l=txt(c,f[0],SEMI,58,i==0?INK:'#FFFFFF',f[1],790,'c',-30); key(opa(l),[[f[3]+0.1,0],[f[3]+0.25,100]],50,30); }
l=svg(c,'Live ring','<circle cx="150" cy="150" r="140" fill="none" stroke="'+B.go+'" stroke-width="12"/>',[0,0,300,300],1,150,150,1710,770); key(scl(l),[[S7[3]+0.1,[0,0]],[S7[3]+0.8,[190,190]]],80,15); key(opa(l),[[S7[3]+0.1,90],[S7[3]+0.8,0]],40,20);

// 8 CALM: music drops out, one chime
c=scene('08 Calm'); bg(c,B.dark); t=CUE.wake;
for(i=0;i<26;i++){ var a=i*2.4,R=300+(i*137)%560; l=rr(c,'Noise '+i,120+(i*53)%160,44,22,C6[i%6],960+Math.cos(a)*R*1.35,Math.max(400+(i*31)%90,720+Math.sin(a)*R*0.6)); pos(l).expression='value+[Math.sin(time*9+'+i+')*14,Math.cos(time*8+'+i*3+')*12]'; key(scl(l),[[t-0.3+(i%5)*0.03,[100,100]],[t+0.05+(i%5)*0.03,[0,0]]],60,40); opa(l).setValue(80); }
for(i=0;i<4;i++){ l=svg(c,'Breath '+i,'<circle cx="400" cy="400" r="390" fill="none" stroke="'+B.soft+'" stroke-width="5"/>',[0,0,800,800],1,400,400,960,700); scl(l).expression='t=time-'+(t+i*0.14)+'; k=t<0?0:1-Math.exp(-t*3); r='+(30+i*13)+'*k*(1+0.06*Math.sin(time*1.6-'+i*0.5+')); [r,r]'; opa(l).setValue([80,50,30,16][i]); }
var mk=mark(c,960,700,80,B.main); pop(mk[0],t,80,1.12); pop(mk[1],t+0.04,80,1.12);
W=words(c,['Too much noise?'],150,960,270,'c',0.1,0.13,WARM); for(i=0;i<W.length;i++) out(W[i],t-0.4,-120); words(c,['Take a breath.'],168,960,275,'c',t-0.1,0.14,WARM);

// 9 ALL: everything in one place
c=scene('09 One place'); blobs(c,[[C6[3],200,240,60],[C6[1],1760,960,85],[C6[4],120,980,70]]); bg(c,B.soft);
function win(n,x,y,s,r,t,kind){ var w=newComp('Window '+n,1000,760,'Rows'),k; card(w,'Frame',900,640,500,380); txt(w,n,SEMI,46,INK,100,140,'l',-25); for(k=0;k<3;k++) rr(w,'Dot '+k,22,22,11,C6[k+1],820+k*36,125);
  if(kind=='bars') for(k=0;k<7;k++){ var h=120+[0,60,30,120,90,190,250][k]; rr(w,'Bar '+k,74,h,20,k==6?B.main:'#CDD0F4',150+k*116,640-h/2); } else if(kind=='grid') for(k=0;k<8;k++) rr(w,'Day '+k,180,190,26,k%3==0?C6[k%6]:'#EEEFF5',195+(k%4)*203,310+Math.floor(k/4)*215); else for(k=0;k<4;k++){ rr(w,'Check '+k,46,46,14,k<2?B.go:'#E3E4EC',130,240+k*108); rr(w,'Line '+k,420+(k*97)%200,26,13,'#D5D7E2',180+(420+(k*97)%200)/2,240+k*108); }
  l=put(c,w,x,y,s); key(pos(l),[[t,[960,1650]],[t+0.62,[x,y]],[4.8,[x,y-26]]],85,14); key(rot(l),[[t,0],[t+0.65,r]],85,14); l.motionBlur=true; }
win('Tasks',420,800,76,-7,0.1+BT*0.6,'list'); win('Calendar',1500,800,76,7,0.1+BT*1.2,'grid'); win('Reports',960,770,92,0,0.1,'bars'); words(c,['All in one place.'],150,960,240,'c',0.15,0.1);

// 10 END: the line again, then logo, button, address
c=scene('10 End'); blobs(c,[[C6[5],160,930,75],[C6[0],560,1080,80],[C6[1],980,1130,95],[C6[3],1400,1080,80],[C6[2],1800,930,80]]); bg(c,B.soft);
W=words(c,['Stop juggling.'],180,960,330,'c',S10[0],BT*0.5,INK,SEMI,'slam').concat(words(c,['Start shipping.'],180,960,520,'c',S10[1],BT*0.5,INK,SEMI,'slam')); for(i=0;i<W.length;i++) out(W[i],CUE.flip-0.3,-160);
lockup(c,960,270,115,INK,CUE.flip); var bw=newComp('Button',700,200,'Rows'); shadow(rr(bw,'Pill',edge(B.cta,MED,52)+130,140,70,INK,350,90),22,12,36); txt(bw,B.cta,MED,52,'#FFFFFF',350,108,'c',-20); pop(put(c,bw,960,500,100),CUE.flip+BT,100,1.08); rise(txt(c,B.url,MED,50,INK,960,650,'c',-20),CUE.flip+BT*1.6,40);

// ===== MAIN =====
var M=newComp('LAUNCH VIDEO',1920,1080,null,PANEL); M.duration=TM.total; M.motionBlur=true;
var NM=['01 Hook','02 Meet','03 List','04 Ask','05 Your OK','06 Three steps','07 Flow','08 Calm','09 One place','10 End'], TR=0.42;
for(i=0;i<10;i++){ var a=S0[ORDER[i]],z=i<9?S0[ORDER[i+1]]:TM.total,L=put(M,by('Scene '+NM[i]),960,540); L.startTime=a-(i?0.1:0); L.inPoint=a-(i?0.1:0); L.outPoint=Math.min(TM.total,z+0.45); L.motionBlur=true;
  var way=i%3; // slide up / slide left / zoom through
  if(i>0){ if(way==1) key(pos(L),[[a-0.1,[960,1640]],[a-0.1+TR,[960,540]]],88,16); else if(way==2) key(pos(L),[[a-0.1,[2900,540]],[a-0.1+TR,[960,540]]],88,16); }
  var ks=[[a-0.1,(i>0&&way==0)?[135,135]:[100,100]],[a-0.1+TR,[100,100]]]; if(i<9) ks.push([z-0.1,[102.5,102.5]],[z+0.35,[90,90]]); else ks.push([TM.total,[103,103]]); key(scl(L),ks,60,25);
  if(i>0&&way==0) key(opa(L),[[a-0.1,0],[a+0.08,100]],40,30); }
l=M.layers.addSolid(rgb(INK),'Fade out',1920,1080,1,DUR); key(opa(l),[[TM.total-0.35,0],[TM.total-0.02,100]],40,40);
writeLn('ok '+M.numLayers);
