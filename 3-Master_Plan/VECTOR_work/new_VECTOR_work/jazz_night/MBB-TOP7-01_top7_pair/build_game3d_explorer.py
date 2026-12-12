from pathlib import Path
import json

OUT = Path(__file__).resolve().parent
PREFIX = 'game3d_opportunity_performance_peer_v1_20261211'
data = (OUT / f'{PREFIX}_interactive_data.json').read_text()
source = r'''
import {useState,useMemo,useRef,useEffect,useHostTheme,useCanvasAction,Button,Select,H1} from "cursor/canvas";
const DATA = JSON.parse(__DATA__);
const COMPANION = __COMPANION__;
const RECORD = __RECORD__;
type Game = [number,number,number,number,number,number,number,string,string,number,number,number];
export default function GameExplorer() {
  const theme=useHostTheme(), dispatch=useCanvasAction();
  const [view,setView]=useState('Final eligible season');
  const [yaw,setYaw]=useState(-40), [pitch,setPitch]=useState(25);
  const [outcome,setOutcome]=useState('all');
  const [maximum,setMaximum]=useState(70);
  const [selected,setSelected]=useState<Game|null>(null);
  const canvas=useRef<HTMLCanvasElement|null>(null);
  const hit=useRef<{x:number,y:number,row:Game}[]>([]);
  const rows=useMemo(()=>(DATA.rows[view] as Game[]).filter(r=>r[0]<=maximum&&(outcome==='all'||r[3]===Number(outcome))),[view,maximum,outcome]);
  const count=DATA.counts.find((r:any)=>r.cohort===view);
  const ordinary=theme.chart.sequence[0]||theme.text.secondary;
  const drafted=theme.chart.sequence[1]||theme.accent.primary;
  useEffect(()=>{setSelected(null)},[view,maximum,outcome]);
  useEffect(()=>{
    const element=canvas.current; if(!element)return;
    function draw(){
      const c=element!; const ctx=c.getContext('2d');if(!ctx)return;
      const width=c.clientWidth,height=510,ratio=window.devicePixelRatio||1;
      c.width=width*ratio;c.height=height*ratio;ctx.setTransform(ratio,0,0,ratio,0,0);
      ctx.clearRect(0,0,width,height);
      const a=yaw*Math.PI/180,b=pitch*Math.PI/180,scale=Math.min(width*.48,320);
      function project(x:number,y:number,z:number){
        const X=x/70-.5,Y=y/70-.5,Z=z/1.3-.5;
        const u=X*Math.cos(a)-Y*Math.sin(a),v=X*Math.sin(a)+Y*Math.cos(a);
        return [width/2+scale*u,height/2-scale*(Z*Math.cos(b)-v*Math.sin(b))];
      }
      function line(p:number[],q:number[],color:string){ctx.beginPath();ctx.strokeStyle=color;ctx.moveTo(p[0],p[1]);ctx.lineTo(q[0],q[1]);ctx.stroke()}
      ctx.globalAlpha=.6;
      const origin=project(0,0,0);
      // Cube edges and numerical ticks retain the same full ranges in both views.
      for(const x of [0,70])for(const y of [0,70])line(project(x,y,0),project(x,y,1.3),theme.stroke.primary);
      for(const z of [0,1.3])for(const q of [0,70]){line(project(q,0,z),project(q,70,z),theme.stroke.primary);line(project(0,q,z),project(70,q,z),theme.stroke.primary)}
      ctx.globalAlpha=1;ctx.fillStyle=theme.text.secondary;ctx.font='11px system-ui';
      for(let t=0;t<=70;t+=10){let p=project(t,0,0);ctx.fillText(String(t),p[0],p[1]+15);p=project(0,t,0);ctx.fillText(String(t),p[0]-15,p[1]+10)}
      for(let t=0;t<=1.21;t+=.2){const p=project(0,0,t);ctx.fillText(t.toFixed(1),p[0]-25,p[1])}
      const labels=[['Minutes in game',...project(70,0,0)],['Points in game',...project(0,70,0)],['Other teammates’ mean game PPM',...project(0,0,1.3)]];
      ctx.font='12px system-ui';ctx.fillStyle=theme.text.primary;
      for(const l of labels){const x=Math.max(12,Math.min(width-230,Number(l[1]))),y=Number(l[2]);ctx.fillText(String(l[0]),x,y+(String(l[0]).startsWith('Other')?-14:34))}
      const positions=rows.map(row=>{const [x,y]=project(row[0],row[1],row[2]);return{x,y,row}});hit.current=positions;
      for(const status of [0,1]){
        ctx.fillStyle=status?drafted:ordinary;ctx.globalAlpha=status?.8:.18;
        for(const p of positions){if(p.row[3]!==status)continue;ctx.beginPath();ctx.arc(p.x,p.y,status?2:1.1,0,Math.PI*2);ctx.fill()}
      }
      ctx.globalAlpha=1;
      if(selected){const [x,y]=project(selected[0],selected[1],selected[2]);ctx.strokeStyle=theme.text.primary;ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(x,y,6,0,Math.PI*2);ctx.stroke();ctx.lineWidth=1}
    }
    draw();const observer=new ResizeObserver(draw);observer.observe(element);return()=>observer.disconnect();
  },[rows,yaw,pitch,selected,theme,ordinary,drafted]);
  return <div style={{background:theme.bg.editor,color:theme.text.primary,padding:24,fontFamily:'system-ui',maxWidth:1200,margin:'auto'}}>
    <H1>Opportunity, scoring and the same-game peer environment</H1>
    <p style={{color:theme.text.secondary}}>2009–2025 men’s college basketball · one dot is a player-game record · exploratory, not a fitted selection surface</p>
    <div style={{display:'flex',gap:12,flexWrap:'wrap',alignItems:'center'}}>
      <Select value={view} onChange={setView} options={['All seasons','Final eligible season'].map(value=>({value,label:value}))}/>
      <Select value={outcome} onChange={setOutcome} options={[{value:'all',label:'Both recorded outcomes'},{value:'0',label:'No recorded draft by 2025'},{value:'1',label:'Recorded drafted by 2025'}]}/>
      <Button onClick={()=>{setYaw(-40);setPitch(25);setMaximum(70);setOutcome('all')}}>Reset view</Button>
    </div>
    <p><strong>{count.plotted_game_rows.toLocaleString()} plottable game records</strong> from {count.players.toLocaleString()} players, including {count.drafted_players} recorded draftees. The 3D view uses a fixed uniform sample of 30,000 game records; {rows.length.toLocaleString()} meet the current display filters.</p>
    <div style={{display:'flex',gap:20,flexWrap:'wrap',fontSize:13}}>
      <span style={{color:ordinary}}>● No recorded draft by 2025</span><span style={{color:drafted}}>● Recorded drafted by 2025</span>
    </div>
    <canvas ref={canvas} style={{width:'100%',height:510,display:'block',cursor:'crosshair'}} onClick={e=>{
      const b=e.currentTarget.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;
      let best=64,found:Game|null=null;for(const p of hit.current){const d=(p.x-x)**2+(p.y-y)**2;if(d<best){best=d;found=p.row}}setSelected(found);
    }}/>
    <div style={{display:'flex',gap:22,flexWrap:'wrap'}}>
      <label>Rotation {yaw}° <input aria-label="Rotation" type="range" min="-180" max="180" value={yaw} onChange={e=>setYaw(Number(e.target.value))}/></label>
      <label>Elevation {pitch}° <input aria-label="Elevation" type="range" min="-75" max="75" value={pitch} onChange={e=>setPitch(Number(e.target.value))}/></label>
      <label>Show up to {maximum} minutes <input aria-label="Maximum minutes shown" type="range" min="1" max="70" value={maximum} onChange={e=>setMaximum(Number(e.target.value))}/></label>
    </div>
    <p style={{fontSize:13,color:theme.text.secondary}}>Rotate to separate overlapping observations; click a point for its saved details. The minutes control only filters the display sample. Neither it nor the outcome control changes eligibility, peer scores or saved results.</p>
    {selected&&<div style={{padding:14,background:theme.fill.tertiary}}>
      <strong>{selected[7]} · {selected[8]} · season {selected[6]}</strong><br/>
      Game {selected[5]}: {selected[0]} minutes, {selected[1]} points; other teammates’ mean PPM {selected[2].toFixed(3)}. {selected[3]?'Recorded drafted by 2025.':'No recorded draft by 2025.'}
      {selected[10]===1&&<p>Explicit DNP flag; zero/missing minutes and points are displayed at the origin only when both are consistent with nonparticipation.</p>}
      {selected[11]===1&&<p>Minute-quality flag: at least one eligible teammate-game record has positive points and zero/missing minutes. Undefined individual PPM does not enter the peer mean; this game remains flagged for verification.</p>}
    </div>}
    <h2 style={{fontSize:18,marginTop:28}}>Why we are looking at individual games</h2>
    <p>A productive brief appearance may be exactly the evidence lost when limited minutes are treated only as a reason for exclusion. This exploration keeps opportunity (minutes), production (points) and eventual recognition (recorded draft status) visible, and adds the surrounding teammates’ realized scoring. It does not turn one excellent showing into proof of repeatable talent—or dismiss that showing because it was brief.</p>
    <p>The peer axis is the equal-weight average of other eligible teammates’ individual points-per-minute rates in the same game, excluding undefined rates and the focal player. It is not a fitted roster-pressure score, a pregame ability measure, or a measure of who shared the court. Teammates who did not play cannot contribute a game PPM, even though they may compete for opportunities.</p>
    <p style={{fontSize:13,color:theme.text.secondary}}>Source: saved ESPN player boxes and the expanded 2009–2025 final-eligible-season membership. Existing team-game coverage and ≥20 season-minute eligibility remain; no new per-game minutes floor. Final season means the saved final eligible team-season. A player’s draft label repeats across games, and unrecorded future drafts are not known lifetime failures. Points and peer production can share pace and scoring-allocation effects. These descriptive views do not establish peer causation.</p>
    <div style={{display:'flex',gap:12,flexWrap:'wrap'}}><Button onClick={()=>dispatch({type:'openFile',path:COMPANION})}>Open full-data companion panels</Button><Button onClick={()=>dispatch({type:'openFile',path:RECORD})}>Open motivation and branch record</Button></div>
  </div>;
}
'''
root=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
source=source.replace('__DATA__',json.dumps(data)).replace('__COMPANION__',json.dumps(str(OUT/f'{PREFIX}_companion_panels.png'))).replace('__RECORD__',json.dumps(str(root/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md')))
(OUT/'MBB-game-opportunity-peer-explorer.canvas.tsx').write_text(source)
print('Prepared self-contained interactive explorer with 60,000 saved game observations.')
