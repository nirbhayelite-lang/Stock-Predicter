import express from 'express';
import cors from 'cors';
import path from 'path';
import multer from 'multer';
import fs from 'fs';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const app = express();
const PORT = 3456;

app.use(cors());
app.use(express.json({ limit: '2mb' }));
app.use(express.static(path.join(__dirname, 'public')));

const docsDir = path.join(__dirname, 'uploads_docs');
if (!fs.existsSync(docsDir)) fs.mkdirSync(docsDir, { recursive: true });
const upload = multer({
  storage: multer.diskStorage({
    destination: (req,file,cb)=>cb(null, docsDir),
    filename: (req,file,cb)=>{ const safe=file.originalname.replace(/[^a-zA-Z0-9._-]/g,'_'); cb(null, Date.now()+'_'+safe); }
  }),
  limits:{ fileSize: 25*1024*1024 }
});

app.get('/api/health', (req,res)=>res.json({ok:true, service:'stock-predictor-v4'}));

app.get('/api/yahoo', async (req,res)=>{
  const symbol=(req.query.symbol||'').toString().trim();
  const range=(req.query.range||'1mo').toString(), interval=(req.query.interval||'1d').toString();
  if(!symbol) return res.status(400).json({error:'symbol required'});
  try{
    const url=`https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(symbol)}?range=${encodeURIComponent(range)}&interval=${encodeURIComponent(interval)}&includePrePost=false`;
    const r=await fetch(url,{headers:{'User-Agent':'Mozilla/5.0','Accept':'application/json'}});
    const j=await r.json();
    if(!r.ok) return res.status(r.status).json({error:'yahoo error',detail:j});
    const result=j?.chart?.result?.[0];
    if(!result) return res.status(404).json({error:'no data',raw:j});
    const q=result.indicators?.quote?.[0]||{}; const ts=result.timestamp||[], closes=q.close||[], opens=q.open||[], highs=q.high||[], lows=q.low||[], volumes=q.volume||[];
    const points=ts.map((t,i)=>({t:t*1000,close:closes[i],open:opens[i],high:highs[i],low:lows[i],volume:volumes[i]})).filter(p=>p.close!=null);
    res.json({symbol,meta:result.meta,points,currency:result.meta?.currency||'',regularMarketPrice:result.meta?.regularMarketPrice??points.at(-1)?.close??null});
  }catch(e){res.status(500).json({error:'fetch failed',detail:String(e)})}
});

app.get('/api/search', async (req,res)=>{
  const q=(req.query.q||'').toString().trim();
  if(!q) return res.status(400).json({error:'q required'});
  try{
    const url=`https://query1.finance.yahoo.com/v1/finance/search?q=${encodeURIComponent(q)}&quotesCount=12&newsCount=0`;
    const r=await fetch(url,{headers:{'User-Agent':'Mozilla/5.0'}});
    const j=await r.json();
    res.json(j);
  }catch(e){res.status(500).json({error:String(e)})}
});

app.get('/api/investing', async (req,res)=>{
  const url=(req.query.url||'').toString().trim();
  if(!url || !url.includes('investing.com')) return res.status(400).json({error:'investing.com url required'});
  try{
    const r=await fetch(url,{headers:{'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36','Accept':'text/html','Accept-Language':'en-US,en;q=0.9'}});
    const html=await r.text();
    const title=(html.match(/<title[^>]*>([^<]+)<\/title>/i)?.[1]||'').trim();
    const priceMatch=html.match(/data-real-value=["']([\d.,]+)["']/);
    res.json({ok:r.ok,status:r.status,title,priceGuess:priceMatch?.[1]||null,blocked:html.includes('Attention Required')||html.includes('cf-challenge')||html.includes('DDoS protection by Cloudflare'),hint:'Use Yahoo symbol instead',htmlSnippet:html.slice(0,2000)});
  }catch(e){res.status(500).json({error:'fetch failed',detail:String(e)})}
});

// docs vault
app.post('/api/docs/upload', upload.array('files',10), (req,res)=>{
  const category=(req.body.category||'other').toString();
  const files=(req.files||[]).map(f=>({original:f.originalname,stored:f.filename,size:f.size,category,url:`/uploads_docs/${f.filename}`}));
  res.json({ok:true,files});
});
app.use('/uploads_docs', express.static(docsDir));
app.get('/api/docs/list', (req,res)=>{
  try{
    const files=fs.readdirSync(docsDir).map(fn=>{
      const st=fs.statSync(path.join(docsDir,fn));
      return {stored:fn, original:fn.replace(/^\d+_/,'') ,size:st.size,mtime:st.mtimeMs,url:`/uploads_docs/${fn}`};
    }).sort((a,b)=>b.mtime-a.mtime);
    res.json({files});
  }catch(e){res.json({files:[]})}
});
app.delete('/api/docs/:name', (req,res)=>{
  const p=path.join(docsDir, path.basename(req.params.name));
  if(!p.startsWith(docsDir)) return res.status(400).json({error:'bad path'});
  try{fs.unlinkSync(p)}catch{}; res.json({ok:true});
});

// Analyze all docs — extracts text/signals to nudge prediction
app.get('/api/docs/analyze', async (req,res)=>{
  let XLSX=null, pdfParse=null;
  try{ XLSX= (await import('xlsx')).default; }catch{}
  try{ pdfParse= (await import('pdf-parse')).default; }catch{}
  const files=fs.existsSync(docsDir)? fs.readdirSync(docsDir): [];
  const results=[];
  let aggregate={sentiment:0, roce:null, roceTrend:null, cashCycleTrend:null, hasAnnual:false, hasRatios:false, signals:[], excerpt:''};
  for(const fn of files){
    const fp=path.join(docsDir,fn), ext=path.extname(fn).toLowerCase();
    const item={file:fn, ext, ok:false, textLen:0, excerpt:'', metrics:{}};
    try{
      if(ext==='.pdf' && pdfParse){
        const buf=fs.readFileSync(fp);
        const data=await pdfParse(buf);
        const text=(data.text||'').slice(0, 12000);
        item.textLen=text.length; item.excerpt=text.slice(0,700).replace(/\s+/g,' ').trim(); item.ok=text.length>200;
        // quick heuristics
        if(/TATA\s*STEEL/i.test(text)) { aggregate.hasAnnual=true; item.metrics.company='TATA STEEL'; }
        if(/ROCE/i.test(text)){
          const m=text.match(/ROCE[^0-9]*([0-9]+\.?[0-9]*)\s*%/i);
          if(m) aggregate.roce=parseFloat(m[1]);
          aggregate.signals.push('Mentions ROCE');
        }
        if(/profit/i.test(text)) aggregate.signals.push('Profit discussed');
        if(/dividend/i.test(text)) aggregate.signals.push('Dividend noted');
        // sentiment-ish
        const pos=(text.match(/growth|profit|increase|strong|record|expansion/gi)||[]).length;
        const neg=(text.match(/loss|decline|risk|challenge|decrease|pressure/gi)||[]).length;
        item.metrics.pos=pos; item.metrics.neg=neg;
        aggregate.sentiment += (pos - neg);
        aggregate.excerpt += ' ' + item.excerpt.slice(0,300);
      } else if((ext==='.xlsx'||ext==='.xls') && XLSX){
        const wb=XLSX.readFile(fp);
        const ws=wb.Sheets[wb.SheetNames[0]];
        const rows=XLSX.utils.sheet_to_json(ws,{header:1});
        item.ok=true; item.excerpt=rows.slice(0,6).map(r=> (r||[]).join(' | ')).join(' \n ').slice(0,700);
        item.textLen=item.excerpt.length;
        aggregate.hasRatios=true;
        // try to parse ROCE row
        const flat=rows.map(r=> (r||[]).join(' ').toLowerCase()).join(' ');
        const roceRow=rows.find(r=> String(r[0]||'').toLowerCase().includes('roce'));
        if(roceRow){
          const vals=roceRow.slice(1).map(v=> parseFloat(v)).filter(v=>!isNaN(v));
          if(vals.length>=2){
            item.metrics.roceSeries=vals;
            aggregate.roce=vals.at(-1);
            // trend
            const first=vals[0], last=vals.at(-1);
            aggregate.roceTrend = last - first;
            aggregate.signals.push(`ROCE trend ${first.toFixed(2)}% → ${last.toFixed(2)}%`);
          }
        }
        const cccRow=rows.find(r=> String(r[0]||'').toLowerCase().includes('cash conversion'));
        if(cccRow){
          const vals=cccRow.slice(1).map(v=> parseFloat(v)).filter(v=>!isNaN(v));
          if(vals.length) aggregate.cashCycleTrend=vals.at(-1)-vals[0];
        }
        aggregate.excerpt += ' ' + item.excerpt.slice(0,300);
      } else if(['.png','.jpg','.jpeg','.webp'].includes(ext)){
        item.ok=true; item.excerpt='Image chart — will be used as visual trend fallback. Upload via chart image drop for pixel analysis.';
        item.textLen=0;
      } else {
        item.excerpt='Unsupported type for auto-parse (upload OK, manual review).';
      }
    }catch(e){ item.error=String(e).slice(0,300); }
    results.push(item);
  }
  // adjustment for predictor
  let adjReturn=0, adjConf=0;
  const notes=[];
  if(aggregate.hasAnnual) notes.push('Annual report detected — fundamentals available.');
  if(aggregate.hasRatios){
    notes.push('Ratios workbook detected — parsed ROCE / cash cycle.');
    if(aggregate.roce!=null){
      if(aggregate.roce>=12) { adjReturn+=0.018; adjConf+=4; notes.push(`ROCE ${aggregate.roce.toFixed(2)}% — healthy, nudging forecast up.`); }
      else if(aggregate.roce<0.2) { adjReturn-=0.006; adjConf-=2; notes.push(`ROCE ${aggregate.roce}% — weak, slight drag.`); }
    }
    if(aggregate.roceTrend!=null){
      if(aggregate.roceTrend>2) { adjReturn+=0.012; notes.push('ROCE improving — positive trend.'); }
      else if(aggregate.roceTrend<-3) { adjReturn-=0.012; notes.push('ROCE softening — caution.'); }
    }
  }
  if(aggregate.sentiment>12) { adjConf+=3; notes.push('Document sentiment leans positive.'); }
  else if(aggregate.sentiment<-8) { adjConf-=3; notes.push('Document sentiment leans cautious.'); }

  res.json({ok:true, files:results, aggregate:{...aggregate, adjReturn, adjConf, notes}});
});

app.get('*', (req,res)=>res.sendFile(path.join(__dirname,'public','index.html')));
app.listen(PORT, ()=>console.log(`STOCK PREDICTOR v4 running at http://localhost:${PORT}`));
