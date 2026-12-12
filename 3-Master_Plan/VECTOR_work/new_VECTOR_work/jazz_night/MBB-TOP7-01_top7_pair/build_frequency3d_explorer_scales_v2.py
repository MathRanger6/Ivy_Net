from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
DATA=(OUT/'game_minutes_PPM_frequency3D_v1_20261211_interactive_data.json').read_text()
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
text=r'''
import {useState,useRef,useEffect,useMemo,useHostTheme,useCanvasAction,Button,Select,H1} from "cursor/canvas";
const DATA=JSON.parse(__DATA__);
const RECORD=__RECORD__;
type Datum=[number,number,number,number,number,number,number,number];
function FrequencyPanel({rows,status,mode,heightMode,ymax,yaw,pitch,summary}:{rows:Datum[],status:number,mode:string,heightMode:string,ymax:number,yaw:number,pitch:number,summary:any}){
 const theme=useHostTheme(), canvas=useRef<HTMLCanvasElement|null>(null), hits=useRef<{x:number,y:number,r:Datum}[]>([]);
 const [picked,setPicked]=useState<Datum|null>(null);
 const field=mode==='counts'?5:6;
 const peerIndex=rows[0][2];
 const zmax=heightMode==='panel'?(mode==='counts'?[[2000,35000,5000,250],[25,200,50,5]][status][peerIndex]:[[2,3,2.5,3],[1,.6,.7,2.5]][status][peerIndex]):heightMode==='row'?(mode==='counts'?[35000,200][status]:[3,2.5][status]):(mode==='counts'?DATA.countmax:DATA.pctmax);
 const color=theme.chart.sequence[status]||theme.accent.primary;
 useEffect(()=>{setPicked(null)},[rows,ymax]);
 useEffect(()=>{
  const el=canvas.current;if(!el)return;
  function draw(){
   const c=el!, ctx=c.getContext('2d');if(!ctx)return;
   const w=c.clientWidth,h=450,dpr=window.devicePixelRatio||1;
   c.width=w*dpr;c.height=h*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,w,h);
   const a=yaw*Math.PI/180,b=pitch*Math.PI/180,scale=Math.min(w*.52,285);
   function project(x:number,y:number,z:number){const X=x/70-.5,Y=y/ymax-.5,Z=z/zmax-.5,u=X*Math.cos(a)-Y*Math.sin(a),v=X*Math.sin(a)+Y*Math.cos(a);return[w/2+scale*u,h/2-scale*(Z*Math.cos(b)-v*Math.sin(b))]}
   function line(p:number[],q:number[]){ctx.beginPath();ctx.moveTo(p[0],p[1]);ctx.lineTo(q[0],q[1]);ctx.stroke()}
   ctx.strokeStyle=theme.stroke.primary;ctx.lineWidth=.7;ctx.globalAlpha=.65;
   for(const x of [0,70])for(const y of [0,ymax])line(project(x,y,0),project(x,y,zmax));
   for(const z of [0,zmax])for(const x of [0,70])line(project(x,0,z),project(x,ymax,z));
   for(const z of [0,zmax])for(const y of [0,ymax])line(project(0,y,z),project(70,y,z));
   const pts=rows.filter(r=>r[4]<=ymax).map(r=>({r,p:project(r[3],r[4],r[field]),base:project(r[3],r[4],0)}));
   ctx.strokeStyle=color;ctx.fillStyle=color;ctx.globalAlpha=.65;
   for(const t of pts){line(t.base,t.p);ctx.beginPath();ctx.arc(t.p[0],t.p[1],1.3,0,2*Math.PI);ctx.fill()}
   hits.current=pts.map(t=>({x:t.p[0],y:t.p[1],r:t.r}));
   ctx.globalAlpha=1;ctx.fillStyle=theme.text.secondary;ctx.font='11px system-ui';
   for(const n of [0,20,40,60]){const p=project(n,0,0);ctx.fillText(String(n),p[0],p[1]+14)}
   for(const n of (ymax===2.5?[0,1,2]:[0,2,4,6])){const p=project(0,n,0);ctx.fillText(String(n),p[0]-12,p[1]+12)}
   for(const n of (mode==='counts'?({2000:[0,500,1000,1500,2000],35000:[0,10000,20000,30000,35000],5000:[0,1000,2000,3000,4000,5000],250:[0,50,100,150,200,250],25:[0,5,10,15,20,25],200:[0,50,100,150,200],50:[0,10,20,30,40,50],5:[0,1,2,3,4,5]} as Record<number,number[]>)[zmax]:[0,zmax/4,zmax/2,3*zmax/4,zmax])){const p=project(0,0,n);ctx.fillText(mode==='counts'?(n>=1000?(n/1000)+'k':String(n)):Number(n.toFixed(3))+'%',p[0]-30,p[1])}
   ctx.fillStyle=theme.text.primary;ctx.font='12px system-ui';
   for(const [label,p,dy] of [['Minutes in game',project(70,0,0),32],['Game PPM',project(0,ymax,0),32],[mode==='counts'?'Number of game records':'Percent of panel records',project(0,0,zmax),-16]] as [string,number[],number][]){ctx.fillText(label,Math.max(8,Math.min(w-170,p[0])),p[1]+dy)}
   if(picked&&picked[4]<=ymax){const p=project(picked[3],picked[4],picked[field]);ctx.strokeStyle=theme.text.primary;ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(p[0],p[1],6,0,2*Math.PI);ctx.stroke()}
  }
  draw();const ro=new ResizeObserver(draw);ro.observe(el);return()=>ro.disconnect();
 },[rows,ymax,yaw,pitch,mode,heightMode,picked,theme]);
 const above=rows.filter(r=>r[4]>ymax).reduce((s,r)=>s+r[5],0);
 return <section style={{minWidth:320,flex:'1 1 440px'}}>
  <h2 style={{fontSize:17,color,marginBottom:4}}>{status?'Recorded drafted by 2025':'No recorded draft by 2025'}</h2>
  <p style={{fontSize:13,marginTop:0,color:theme.text.secondary}}>{summary.game_records.toLocaleString()} game records · {summary.players.toLocaleString()} players · {above.toLocaleString()} records above current PPM display</p>
  <p style={{fontWeight:600}}>Height scale: 0–{zmax.toLocaleString()}{mode==='counts'?' game records':'% of panel records'}</p>
  <canvas ref={canvas} style={{width:'100%',height:450,display:'block',cursor:'crosshair'}} onClick={e=>{const b=e.currentTarget.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;let best=100,found:Datum|null=null;for(const t of hits.current){const d=(x-t.x)**2+(y-t.y)**2;if(d<best){best=d;found=t.r}}setPicked(found)}}/>
  {picked&&<p style={{background:theme.fill.tertiary,padding:12}}><strong>{picked[3]} minutes · {picked[4].toFixed(3)} PPM</strong><br/>{picked[5].toLocaleString()} game records at this exact combination = {picked[6].toFixed(4)}% of {picked[7].toLocaleString()} panel records.</p>}
 </section>
}
export default function FrequencyExplorer(){
 const theme=useHostTheme(),dispatch=useCanvasAction();
 const [co,setCo]=useState('0'),[peer,setPeer]=useState('1'),[mode,setMode]=useState('counts'),[range,setRange]=useState('2.5');
 const [heightMode,setHeightMode]=useState('panel');
 const [yaw,setYaw]=useState(-55),[pitch,setPitch]=useState(28);
 const cohort=co==='0'?'All seasons':'Final eligible season';
 const groups=useMemo(()=>[0,1].map(status=>(DATA.rows as Datum[]).filter(r=>r[0]===Number(co)&&r[1]===status&&r[2]===Number(peer))),[co,peer]);
 return <main style={{padding:24,maxWidth:1250,margin:'auto',fontFamily:'system-ui',background:theme.bg.editor,color:theme.text.primary}}>
  <H1>How often each minutes / PPM combination occurs</H1>
  <p style={{color:theme.text.secondary}}>2009–2025 men’s college basketball · exact observed coordinates · no sampling, new bins or smoothing</p>
  <div style={{display:'flex',gap:12,flexWrap:'wrap'}}>
   <Select value={co} onChange={setCo} options={[{value:'0',label:'All seasons'},{value:'1',label:'Final eligible season'}]}/>
   <Select value={peer} onChange={setPeer} options={['0–<0.2','0.2–<0.4','0.4–<0.6','≥0.6'].map((label,i)=>({value:String(i),label:'Peer mean PPM '+label}))}/>
   <Select value={mode} onChange={setMode} options={[{value:'counts',label:'Height: game-record count'},{value:'percentages',label:'Height: percent of panel'}]}/>
   <Select value={heightMode} onChange={setHeightMode} options={[{value:'panel',label:'Separate scale for each panel'},{value:'row',label:'Separate draft-status height scales'},{value:'shared',label:'Original shared height scale'}]}/>
   <Select value={range} onChange={setRange} options={[{value:'2.5',label:'PPM detail: 0–2.5'},{value:'7.2',label:'PPM full range: 0–7.2'}]}/>
  </div>
  <p>Floor: minutes and game PPM. Height: {mode==='counts'?'number of game records at each exact combination.':'percentage of game records in that draft-status / peer-range panel; each full-range panel sums to 100%.'} Peer environment remains a separate panel choice.</p>
  <p style={{fontWeight:600}}>{heightMode==='panel'?'Different panel scales: inspect each numeric height axis. Limits stay fixed across both season views.':heightMode==='row'?(mode==='counts'?'Different height scales: no recorded draft 0–35,000; drafted 0–200 (175× vertical enlargement).':'Different height scales: no recorded draft 0–3%; drafted 0–2.5% (1.2× vertical enlargement).'):'Shared heights: direct height comparison across statuses is preserved.'} {heightMode!=='shared'?' Compare shapes and locations; apparent heights across panels are not directly comparable.':''}</p>
  <div style={{display:'flex',gap:24,flexWrap:'wrap'}}>{[0,1].map(status=><FrequencyPanel key={status} status={status} rows={groups[status]} mode={mode} heightMode={heightMode} ymax={Number(range)} yaw={yaw} pitch={pitch} summary={DATA.panel_counts.find((r:any)=>r.cohort===cohort&&r.Y_draft===status&&r.peer_slice===Number(peer))}/>)}</div>
  <div style={{display:'flex',gap:24,flexWrap:'wrap',alignItems:'center'}}>
   <label>Rotation {yaw}° <input aria-label="Rotate both panels" type="range" min="-180" max="180" value={yaw} onChange={e=>setYaw(Number(e.target.value))}/></label>
   <label>Elevation {pitch}° <input aria-label="Elevate both panels" type="range" min="0" max="85" value={pitch} onChange={e=>setPitch(Number(e.target.value))}/></label>
   <Button onClick={()=>{setYaw(-55);setPitch(28)}}>Reset angle</Button>
  </div>
  <p style={{fontSize:13,color:theme.text.secondary}}>Click a tower’s tip to read its count and percentage. Rotation is synchronized. Tall stems can hide small ones; the original flat figures remain available. Detail views never renormalize the denominator.</p>
  <h2 style={{fontSize:18}}>Why try this view?</h2>
  <p>Stacking observations makes frequency tangible: a rare productive brief showing should look different from a combination repeated thousands of times. Counts show absolute frequency; percentages compare shapes despite unequal group sizes. A short tower is not a judgment about the value or talent demonstrated by that performance.</p>
  <p style={{fontSize:13,color:theme.text.secondary}}>Source: saved ESPN game records and the unchanged 2009–2025 eligibility and draft lookup. Every positive-minute plottable record contributes. Games repeat players; frequency is not a count of distinct people, and percentages are not selection probabilities. Zero-minute records have undefined PPM and remain saved separately. The peer measure is realized same-game LOO teammate PPM, not fitted roster pressure. No recorded draft by 2025 is not known lifetime nonselection.</p>
  <Button onClick={()=>dispatch({type:'openFile',path:RECORD})}>Open motivation, figures and branch record</Button>
 </main>
}
'''
text=text.replace('__DATA__',json.dumps(DATA)).replace('__RECORD__',json.dumps(str(ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md')))
(OUT/'MBB-game-frequency-towers-scales-v2.canvas.tsx').write_text(text)
print('Prepared version 2 explorer with labeled shared and separate-row height scales; original preserved.')
