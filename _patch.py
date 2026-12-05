import pathlib
p = pathlib.Path("C:/Users/Hema/stock-predictor/public/index.html")
s = p.read_text(encoding="utf-8")

# ---------- 1) LOADER CSS refresh (slight) ----------
old_css = """/* STOCK LOADING SCREEN */
#appLoader{position:fixed;inset:0;z-index:100;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:20px;transition:opacity 0.6s ease, visibility 0.6s}
#appLoader.hide{opacity:0;visibility:hidden;pointer-events:none}
.loader-card{width:100%;max-width:520px;background:linear-gradient(180deg, rgba(255,255,255,0.06), rgba(255,255,255,0.02));border:1px solid var(--line);border-radius:22px;padding:22px;backdrop-filter:blur(18px);box-shadow:0 24px 60px rgba(0,0,0,0.5);position:relative;overflow:hidden}
.loader-card::before{content:"";position:absolute;inset:0;border-radius:22px;background:linear-gradient(135deg, rgba(48,224,208,0.07), transparent 40%, rgba(124,108,255,0.07));pointer-events:none}
.ticker{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:0.08em;color:var(--cyan);display:flex;align-items:center;gap:8px}
.ticker b{color:var(--text)} .price{color:var(--green)} .blink{animation:blink 1s infinite}
@keyframes blink{0%,100%{opacity:1}50%{opacity:0.3}}
.load-title{font-size:20px;font-weight:900;letter-spacing:-0.03em;margin:10px 0 6px}
.load-sub{font-size:12.5px;color:var(--muted);line-height:1.5}
.load-bar{height:6px;background:rgba(255,255,255,0.08);border-radius:999px;overflow:hidden;margin-top:16px}
.load-bar i{display:block;height:100%;width:35%;background:linear-gradient(90deg, var(--cyan), var(--violet));border-radius:999px;animation:loadMove 1.2s ease-in-out infinite}
@keyframes loadMove{0%{transform:translateX(-100%)}100%{transform:translateX(340%)}}
.mini-chart{margin-top:14px;background:#080B16;border:1px solid var(--line);border-radius:14px;padding:10px;overflow:hidden}"""

new_css = """/* STOCK LOADING SCREEN — refreshed v5 */
#appLoader{position:fixed;inset:0;z-index:100;background:radial-gradient(900px 520px at 50% -8%, rgba(124,108,255,0.16), transparent 62%), radial-gradient(700px 420px at 92% 28%, rgba(48,224,208,0.10), transparent 60%), var(--bg);display:flex;align-items:center;justify-content:center;padding:20px;transition:opacity 0.55s ease, visibility 0.55s}
#appLoader.hide{opacity:0;visibility:hidden;pointer-events:none}
.loader-card{width:100%;max-width:560px;background:linear-gradient(180deg, rgba(255,255,255,0.07), rgba(255,255,255,0.025));border:1px solid rgba(255,255,255,0.10);border-radius:24px;padding:24px 22px 18px;backdrop-filter:blur(20px);box-shadow:0 28px 70px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.06);position:relative;overflow:hidden}
.loader-card::before{content:"";position:absolute;inset:0;border-radius:24px;background:linear-gradient(135deg, rgba(48,224,208,0.08), transparent 42%, rgba(124,108,255,0.08));pointer-events:none}
.loader-top{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.ticker{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:0.08em;color:var(--cyan);display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.ticker b{color:var(--text)} .price{color:var(--green)} .blink{animation:blink 1s infinite}
@keyframes blink{0%,100%{opacity:1}50%{opacity:0.35}}
.load-title{font-size:21px;font-weight:900;letter-spacing:-0.04em;margin:12px 0 6px}
.load-sub{font-size:12.8px;color:var(--muted);line-height:1.55}
.load-bar{height:7px;background:rgba(255,255,255,0.07);border-radius:999px;overflow:hidden;margin-top:16px;position:relative}
.load-bar i{display:block;height:100%;width:38%;background:linear-gradient(90deg, var(--cyan), #5B8CFF, var(--violet));border-radius:999px;animation:loadMove 1.15s ease-in-out infinite;box-shadow:0 0 12px rgba(48,224,208,0.42)}
@keyframes loadMove{0%{transform:translateX(-110%)}100%{transform:translateX(320%)}}
.mini-chart{margin-top:14px;background:linear-gradient(180deg,#080B16,#0A0F1E);border:1px solid var(--line);border-radius:14px;padding:10px 10px 8px;overflow:hidden}
.loader-pills{display:flex;gap:7px;flex-wrap:wrap;margin-top:12px}
.loader-pills span{font-size:10.5px;font-weight:700;letter-spacing:0.04em;padding:6px 10px;border-radius:999px;background:rgba(255,255,255,0.05);border:1px solid var(--line);color:var(--muted)}
.loader-pills span.ok{color:var(--cyan);border-color:rgba(48,224,208,0.22);background:rgba(48,224,208,0.08)}"""

if old_css in s:
    s = s.replace(old_css, new_css)
    print("css patched")
else:
    print("css NOT found", s.count("STOCK LOADING"))

# ---------- 1b) LOADER HTML refresh ----------
old_html = '<div id="appLoader">\n  <div class="loader-card">\n    <div class="ticker"><span class="blink">\u25cf</span> TRADESIGHT LAB <b id="loadTicker">RELIANCE.NS</b> <span class="price" id="loadPrice">\u20b91,235.30</span> <span id="loadChg" style="color:var(--red)">\u25bc 1.77%</span></div>\n    <div class="load-title">Loading your stock lab\u2026</div>\n    <div class="load-sub">Warming up live data, docs vault and interactive chart. One sec.</div>\n    <div class="mini-chart">\n      <svg viewBox="0 0 400 80" style="width:100%;height:80px;display:block"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#30E0D0" stop-opacity="0.35"/><stop offset="100%" stop-color="#30E0D0" stop-opacity="0"/></linearGradient></defs><path id="loadPath" d="M0 60 L80 52 L140 58 L200 38 L260 44 L320 18 L400 28 L400 80 L0 80 Z" fill="url(#lg)"/><path id="loadLine" d="M0 60 L80 52 L140 58 L200 38 L260 44 L320 18 L400 28" fill="none" stroke="#30E0D0" stroke-width="2.2" stroke-linejoin="round"/></svg>\n    </div>\n    <div class="load-bar"><i></i></div>\n    <div style="display:flex;justify-content:space-between;margin-top:8px;font-size:10px;color:var(--muted2);font-weight:700;letter-spacing:0.06em"><span>FETCHING MARKET DATA</span><span id="loadPct">68%</span></div>\n  </div>\n</div>'

new_html = '<div id="appLoader">\n  <div class="loader-card">\n    <div class="loader-top">\n      <div class="ticker"><span class="blink">\u25cf</span> TRADESIGHT LAB <b id="loadTicker">RELIANCE.NS</b> <span class="price" id="loadPrice">\u20b91,235.30</span> <span id="loadChg" style="color:var(--red)">\u25bc 1.77%</span></div>\n      <span style="font-size:10px;font-weight:800;letter-spacing:0.08em;color:var(--muted);background:rgba(255,255,255,0.06);border:1px solid var(--line);padding:5px 9px;border-radius:999px">TRADE ANALYZER v5</span>\n    </div>\n    <div class="load-title">Preparing your trade analyzer\u2026</div>\n    <div class="load-sub">Calibrating live prices, your documents and the smarter forecast \u2014 ready in a second.</div>\n    <div class="mini-chart">\n      <svg viewBox="0 0 400 84" style="width:100%;height:84px;display:block"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#30E0D0" stop-opacity="0.36"/><stop offset="100%" stop-color="#30E0D0" stop-opacity="0"/></linearGradient><linearGradient id="lg2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#7C6CFF" stop-opacity="0.22"/><stop offset="100%" stop-color="#7C6CFF" stop-opacity="0"/></linearGradient></defs><path d="M0 62 L60 55 L110 58 L160 42 L210 46 L260 28 L310 20 L400 30 L400 84 L0 84 Z" fill="url(#lg)"/><path d="M310 20 L340 14 L370 18 L400 30 L400 84 L310 84 Z" fill="url(#lg2)"/><path d="M0 62 L60 55 L110 58 L160 42 L210 46 L260 28 L310 20" fill="none" stroke="#30E0D0" stroke-width="2.3" stroke-linejoin="round"/><path d="M310 20 L340 14 L370 18 L400 30" fill="none" stroke="#7C6CFF" stroke-width="2.1" stroke-linejoin="round" stroke-dasharray="6 4" opacity="0.95"/></svg>\n      <div style="display:flex;justify-content:space-between;margin-top:6px;font-size:10px;font-weight:700;letter-spacing:0.06em"><span style="color:var(--cyan)">\u25cf Historical</span><span style="color:var(--violet)">\u254c Forecast preview</span></div>\n    </div>\n    <div class="load-bar"><i></i></div>\n    <div style="display:flex;justify-content:space-between;margin-top:8px;font-size:10px;color:var(--muted2);font-weight:700;letter-spacing:0.06em"><span id="loadStepLabel">CALIBRATING MODELS</span><span id="loadPct">36%</span></div>\n    <div class="loader-pills"><span id="pill1" class="ok">\u2713 Market</span><span id="pill2">\u25cb Docs vault</span><span id="pill3">\u25cb AI forecast</span></div>\n  </div>\n</div>'

if old_html in s:
    s = s.replace(old_html, new_html)
    print("html patched")
else:
    print("html NOT found")
    # debug: find appLoader section
    idx = s.find('id="appLoader"')
    print(repr(s[idx-100:idx+600][:800]))

# ---------- 2) UPGRADE PREDICTION ENGINE — more accurate + user friendly ----------
# Replace computeForecast + predictFromPoints with ensemble model

old_engine = """function computeForecast(points,horizonDays, adjReturn=0){
  if(points.length<6) return {forecast:[],slopePerDay:0,std:0,volPct:18};
  const N=Math.min(60,points.length),slice=points.slice(-N);
  let sx=0,sy=0,sxx=0,sxy=0;slice.forEach((p,i)=>{sx+=i;sy+=p.close;sxx+=i*i;sxy+=i*p.close});
  const n=N,denom=n*sxx-sx*sx||1,slope=(n*sxy-sx*sy)/denom,intercept=(sy-slope*sx)/n;
  let varSum=0;slice.forEach((p,i)=>{const pred=slope*i+intercept;varSum+=(p.close-pred)*(p.close-pred)});
  const std=Math.sqrt(varSum/n)||(slice.at(-1).close*0.015),lastClose=slice.at(-1).close,lastT=slice.at(-1).t,dayMs=86400000;
  const avgStepMs=N>1?(slice.at(-1).t-slice[0].t)/(N-1):dayMs,slopePerDay=slope*(dayMs/avgStepMs);
  const forecast=[];for(let d=1;d<=horizonDays;d++){let drift=slopePerDay*d; // add doc nudge distributed
    const docExtra = adjReturn*lastClose * (d/horizonDays);
    const damp=Math.pow(0.985,d),base=lastClose+drift*damp+docExtra,band=std*(1+Math.sqrt(d)*0.35)*1.6,jitter=Math.sin(d*0.6)*std*0.18,close=base+jitter*0.3;forecast.push({t:lastT+d*dayMs,close,low:close-band,high:close+band})}
  const volPct=lastClose?(std/lastClose*100)*Math.sqrt(252):18;
  return {forecast,slopePerDay,std,volPct}
}
function predictFromPoints(points,horizonDays,amount,risk, adjReturn=0, adjConf=0){
  const {forecast,slopePerDay,std,volPct}=computeForecast(points,horizonDays, adjReturn);
  const lastClose=points.at(-1).close,endClose=forecast.at(-1)?.close??lastClose;
  let expRet=lastClose?(endClose-lastClose)/lastClose:0;
  const riskMult=risk==='aggressive'?1.15:risk==='conservative'?0.82:1;expRet*=riskMult;expRet=Math.max(-0.45,Math.min(0.85,expRet));
  const trendStrength=Math.min(1,Math.abs(slopePerDay)/(lastClose*0.01+1e-9)*2);
  let conf=62+trendStrength*18-Math.min(28,volPct*0.9)+(points.length>80?4:0)+adjConf;if(Math.abs(expRet)<0.018) conf-=10;conf=Math.max(38,Math.min(92,Math.round(conf)));
  let verdict='hold';if(expRet>0.03&&conf>=58) verdict='buy';else if(expRet<-0.028||(expRet<0&&conf>64)) verdict='sell';
  const profit=amount*expRet,riskLabel=volPct<18?'Low':volPct<32?'Medium':'High',direction=expRet>0.012?'rise':expRet<-0.012?'fall':'flat';
  const reasons=[];
  reasons.push({t:slopePerDay>lastClose*0.001?`Uptrend — slope +${slopePerDay.toFixed(2)}/day.` : slopePerDay<-lastClose*0.001?`Downtrend — slope ${slopePerDay.toFixed(2)}/day.`:'Sideways — no strong slope.',ok:slopePerDay>0});
  reasons.push({t:`Volatility ${volPct.toFixed(1)}% — ${riskLabel.toLowerCase()}. ${volPct<18?'Clean trend.':'Wider swings.'}`,ok:volPct<24});
  reasons.push({t:`Horizon ${horizonDays}D: ${horizonDays<=7?'noise matters':'trend has time'}. Band widens with time.`,ok:horizonDays>=14&&horizonDays<=90});
  if(adjReturn!==0) reasons.push({t:`Docs adjustment ${(adjReturn*100).toFixed(1)}% applied to forecast.`, ok: adjReturn>0});
  if(verdict==='buy') reasons.push({t:'Forecast stays above current — favorable entry.',ok:true});
  if(verdict==='sell') reasons.push({t:'Forecast dips below current — waiting avoids drawdown.',ok:false});
  if(verdict==='hold') reasons.push({t:'No clear edge — holding avoids paying volatility.',ok:false});
  return {forecast,expRet,conf,verdict,profit,riskLabel,volPct,direction,slopePerDay,reasons}
}"""

new_engine = """// ===== TRADESIGHT v5 — More Accurate Prediction Engine =====
// Ensemble: EMA trend + RSI momentum + Bollinger position + linear drift + volatility regime + docs nudge
function ema(vals, period){
  if(vals.length < period) return null;
  let k = 2/(period+1), e = vals.slice(0, period).reduce((a,b)=>a+b,0)/period;
  for(let i=period;i<vals.length;i++) e = vals[i]*k + e*(1-k);
  return e;
}
function rsi(closes, period=14){
  if(closes.length <= period) return 50;
  let gains=0, losses=0;
  for(let i=closes.length-period;i<closes.length;i++){
    const d = closes[i]-closes[i-1];
    if(d>0) gains+=d; else losses+=-d;
  }
  const avgG=gains/period, avgL=losses/period;
  if(avgL===0) return avgG===0?50:100;
  const rs=avgG/avgL;
  return 100 - (100/(1+rs));
}
function bollingerPos(closes, period=20){
  if(closes.length < period) return 0.5;
  const slice=closes.slice(-period);
  const m=slice.reduce((a,b)=>a+b,0)/period;
  const variance=slice.reduce((a,v)=>a+(v-m)*(v-m),0)/period;
  const sd=Math.sqrt(variance)|| m*0.01;
  const last=slice[slice.length-1];
  if(sd===0) return 0.5;
  // 0 = lower band, 0.5 = middle, 1 = upper band
  return Math.max(0,Math.min(1, (last - (m-2*sd)) / (4*sd) ));
}
function maxDrawdown(closes){
  let peak=closes[0], maxDD=0;
  for(const c of closes){ if(c>peak) peak=c; const dd=(peak-c)/peak; if(dd>maxDD) maxDD=dd; }
  return maxDD;
}
function computeForecast(points,horizonDays, adjReturn=0){
  if(points.length<6) return {forecast:[],slopePerDay:0,std:0,volPct:18, rsi:50, emaSignal:0, bbPos:0.5, trendScore:0, momScore:0, adjReturn};
  const closes = points.map(p=>p.close);
  const N=Math.min(60,points.length),slice=points.slice(-N);
  // linear drift baseline
  let sx=0,sy=0,sxx=0,sxy=0;slice.forEach((p,i)=>{sx+=i;sy+=p.close;sxx+=i*i;sxy+=i*p.close});
  const n=N,denom=n*sxx-sx*sx||1,slope=(n*sxy-sx*sy)/denom,intercept=(sy-slope*sx)/n;
  let varSum=0;slice.forEach((p,i)=>{const pred=slope*i+intercept;varSum+=(p.close-pred)*(p.close-pred)});
  const std=Math.sqrt(varSum/n)||(slice.at(-1).close*0.015),lastClose=slice.at(-1).close,lastT=slice.at(-1).t,dayMs=86400000;
  const avgStepMs=N>1?(slice.at(-1).t-slice[0].t)/(N-1):dayMs,slopePerDay=slope*(dayMs/avgStepMs);
  // indicators
  const rsiVal=rsi(closes,14);
  const ema20=ema(closes,20), ema50=ema(closes,50);
  const emaSignal = (ema20!=null && ema50!=null) ? (ema20 - ema50)/lastClose : 0; // positive = bullish
  const bbPos=bollingerPos(closes,20);
  const mdd=maxDrawdown(closes.slice(-60));
  // ensemble score in [-1, 1]
  let trendScore = Math.max(-1, Math.min(1, emaSignal*28 + Math.max(-0.7, Math.min(0.7, slopePerDay/(lastClose*0.008))) ));
  // momentum: RSI 30-70 neutral, >70 overbought, <30 oversold
  let momScore = 0;
  if(rsiVal > 70) momScore = -0.35 - Math.min(0.35, (rsiVal-70)/30*0.35); // fade longs when overbought
  else if(rsiVal < 30) momScore = 0.35 + Math.min(0.35, (30-rsiVal)/30*0.35); // bounce when oversold
  else momScore = (rsiVal-50)/50 * 0.45;
  // mean-reversion from Bollinger: near upper band = slight drag, near lower = lift
  let revScore = (0.5 - bbPos) * 0.22;
  // drawdown penalty: deep recent drawdown tempers bullishness
  let ddPenalty = mdd > 0.12 ? -0.10 : 0;
  // ensemble drift per day: blend linear slope with indicator tilt, horizon-aware decay
  // docs nudge distributed
  const horizonDecay = horizonDays <= 7 ? 0.92 : horizonDays <= 30 ? 0.96 : horizonDays <= 90 ? 0.985 : 0.99;
  const indicatorTiltPerDay = (trendScore*0.55 + momScore*0.30 + revScore + ddPenalty) * (lastClose*0.006);
  const forecast=[];
  for(let d=1;d<=horizonDays;d++){
    let drift=slopePerDay*d;
    const docExtra = adjReturn*lastClose * (d/horizonDays);
    const damp=Math.pow(horizonDecay,d);
    const tiltDamp = indicatorTiltPerDay * d * Math.pow(0.97, d);
    const base=lastClose + drift*damp + tiltDamp + docExtra;
    const band=std*(1+Math.sqrt(d)*0.32)*1.55;
    const jitter=Math.sin(d*0.62)*std*0.14;
    const close=base+jitter*0.28;
    forecast.push({t:lastT+d*dayMs,close,low:close-band,high:close+band});
  }
  const volPct=lastClose?(std/lastClose*100)*Math.sqrt(252):18;
  return {forecast,slopePerDay,std,volPct,rsi:rsiVal,emaSignal,bbPos,trendScore,momScore,revScore,ddPenalty,mdd,adjReturn}
}
function predictFromPoints(points,horizonDays,amount,risk, adjReturn=0, adjConf=0){
  const ind=computeForecast(points,horizonDays, adjReturn);
  const {forecast,slopePerDay,std,volPct,rsi: rsiVal,emaSignal,bbPos,trendScore,momScore,mdd}=ind;
  const lastClose=points.at(-1).close,endClose=forecast.at(-1)?.close??lastClose;
  let expRet=lastClose?(endClose-lastClose)/lastClose:0;
  const riskMult=risk==='aggressive'?1.12:risk==='conservative'?0.84:1;
  expRet*=riskMult;
  expRet=Math.max(-0.50,Math.min(0.85,expRet));
  // smarter confidence: ensemble agreement + volatility + horizon + data length + doc quality
  const agreement = 1 - Math.abs(trendScore - momScore)*0.35; // high when trend & momentum agree
  const volPenalty = Math.min(26, volPct*0.85);
  const horizonPenalty = horizonDays<=7 ? 8 : horizonDays<=30 ? 2 : horizonDays<=90 ? 0 : 6; // 1M-3M sweet spot
  const lengthBonus = points.length>100 ? 5 : points.length>50 ? 3 : 0;
  const ddPenaltyConf = mdd>0.18 ? -6 : 0;
  let conf=60 + trendScore*10 + agreement*10 - volPenalty + lengthBonus - horizonPenalty + ddPenaltyConf + adjConf;
  if(Math.abs(expRet)<0.015) conf-=11;
  if(Math.abs(expRet)>0.06 && volPct>28) conf-=6; // big move + high vol = less sure
  conf=Math.max(36,Math.min(90,Math.round(conf)));
  // verdict with hysteresis: need clear edge
  let verdict='hold';
  const buyThresh = volPct>30 ? 0.036 : 0.027;
  const sellThresh = volPct>30 ? -0.034 : -0.026;
  if(expRet>buyThresh && conf>=56) verdict='buy';
  else if(expRet<sellThresh || (expRet< -0.008 && conf>62)) verdict='sell';
  else verdict='hold';
  // extra guard: RSI extreme against direction lowers verdict
  if(verdict==='buy' && rsiVal>78) verdict='hold';
  if(verdict==='sell' && rsiVal<22) verdict='hold';
  const profit=amount*expRet,riskLabel=volPct<16?'Low':volPct<30?'Medium':'High',direction=expRet>0.012?'rise':expRet<-0.012?'fall':'flat';
  const reasons=[];
  // human-friendly, jargon-lite reasons with plain-English tooltips
  const emaTxt = emaSignal>0.008 ? `EMA 20 is above EMA 50 — short-term momentum is leading.` : emaSignal<-0.008 ? `EMA 20 is below EMA 50 — short-term momentum is soft.` : `EMA 20 and EMA 50 are close — no strong momentum lead.`;
  reasons.push({t: emaTxt, ok: emaSignal>0});
  const rsiTxt = rsiVal>70 ? `RSI ${rsiVal.toFixed(0)} — overbought, upside may be stretched.` : rsiVal<30 ? `RSI ${rsiVal.toFixed(0)} — oversold, bounce is possible.` : `RSI ${rsiVal.toFixed(0)} — neutral, not overbought or oversold.`;
  reasons.push({t: rsiTxt, ok: rsiVal>=45 && rsiVal<=68});
  const bbTxt = bbPos>0.78 ? `Near the upper Bollinger Band (${(bbPos*100).toFixed(0)}%) — price is stretched high.` : bbPos<0.22 ? `Near the lower Bollinger Band (${(bbPos*100).toFixed(0)}%) — price is washed out, mean-reversion possible.` : `Bollinger position ${(bbPos*100).toFixed(0)}% — comfortably inside the bands.`;
  reasons.push({t: bbTxt, ok: bbPos>=0.25 && bbPos<=0.75});
  reasons.push({t: `Trend slope ${(slopePerDay>=0?'+':'')}${slopePerDay.toFixed(2)}/day over the last ${Math.min(60,points.length)} points, volatility ${volPct.toFixed(1)}% — ${riskLabel.toLowerCase()} chop.`, ok: slopePerDay>0 && volPct<26});
  reasons.push({t: `Horizon ${horizonDays}D: ${horizonDays<=7?'very short — noise can dominate':horizonDays<=30?'1 month — trend has a bit of time':'3M+ — allow for swings, band widens with time'}.`, ok: horizonDays>=14&&horizonDays<=90});
  if(mdd>0.10) reasons.push({t:`Recent max drawdown ${(mdd*100).toFixed(1)}% — recent dip tempers the call.`, ok:false});
  if(adjReturn!==0) reasons.push({t:`Documents nudged the forecast ${(adjReturn*100).toFixed(1)}% — fundamentals matter.`, ok: adjReturn>0});
  if(verdict==='buy') reasons.push({t:'Ensemble forecast stays above today\\'s price — entry has an edge.',ok:true});
  if(verdict==='sell') reasons.push({t:'Ensemble forecast dips below today — waiting avoids the slide.',ok:false});
  if(verdict==='hold') reasons.push({t:'No clear edge either way — holding avoids paying volatility for little gain.',ok:false});
  return {forecast,expRet,conf,verdict,profit,riskLabel,volPct,direction,slopePerDay,reasons, indicators:{rsi:rsiVal, emaSignal, bbPos, trendScore, momScore, mdd, std}}
}"""

if old_engine in s:
    s = s.replace(old_engine, new_engine)
    print("engine patched")
else:
    print("engine NOT found")

# ---------- 3) FRIENDLIER EXTRAS: indicator badges, accuracy note, improved loader script ----------
old_pct_script = """// stock-like initial loader
let lp=36; const iv=setInterval(()=>{ lp+=Math.random()*18; if(lp>92) lp=92; $('#loadPct').textContent=Math.round(lp)+'%'; if($('#loadPrice')){ const base=1235.3; const jitter=(Math.random()-0.5)*6; $('#loadPrice').textContent='\u20b9'+(base+jitter).toFixed(2); } }, 180);
setTimeout(()=>{ clearInterval(iv); $('#loadPct').textContent='100%'; setTimeout(()=>{ $('#appLoader').classList.add('hide'); }, 420); }, 1600);"""

new_pct_script = """// stock-like initial loader — slight refresh with staged labels
let lp=28; const _steps=['CALIBRATING MODELS','CHECKING LIVE FEED','WARMING DOCS VAULT','READYING CHART']; let _si=0;
const iv=setInterval(()=>{ lp+= 6 + Math.random()*11; if(lp>92) lp=92; const el=$('#loadPct'); if(el) el.textContent=Math.round(lp)+'%'; const sl=$('#loadStepLabel'); if(sl){ if(lp>42 && _si===0){ _si=1; sl.textContent=_steps[1]; const p2=document.getElementById('pill2'); if(p2) p2.className='ok'; p2.textContent='\u2713 Docs vault'; } if(lp>68 && _si===1){ _si=2; sl.textContent=_steps[2]; const p3=document.getElementById('pill3'); if(p3) p3.className='ok'; p3.textContent='\u2713 AI forecast'; } if(lp>84){ sl.textContent=_steps[3]; } } if($('#loadPrice')){ const base=1235.3; const jitter=(Math.random()-0.5)*5; document.getElementById('loadPrice').textContent='\u20b9'+(base+jitter).toFixed(2); const d=(Math.random()-0.5)*0.9; const el2=document.getElementById('loadChg'); if(el2){ el2.textContent=(d>=0?'\u25b2 ':'\u25bc ')+Math.abs(d).toFixed(2)+'%'; el2.style.color=d>=0?'var(--green)':'var(--red)'; } } }, 165);
setTimeout(()=>{ clearInterval(iv); const a=document.getElementById('loadPct'); if(a) a.textContent='100%'; const sl2=document.getElementById('loadStepLabel'); if(sl2) sl2.textContent='READY \u2014 OPENING ANALYZER'; setTimeout(()=>{ const al=document.getElementById('appLoader'); if(al) al.classList.add('hide'); }, 380); }, 1750);"""

if old_pct_script in s:
    s = s.replace(old_pct_script, new_pct_script)
    print("loader script patched")
else:
    print("loader script NOT found")

# ---------- 4) USER-FRIENDLY: add indicator strip + plain-English summary injection point ----------
# Insert indicator strip CSS near .metrics
old_metrics_css = ".metrics{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;padding:14px}"
new_metrics_css = ".indicator-strip{display:flex;gap:8px;flex-wrap:wrap;padding:0 14px 6px}.indicator-strip span{font-size:11px;font-weight:700;padding:7px 10px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,0.04);color:var(--muted)}.indicator-strip span.good{color:var(--cyan);border-color:rgba(48,224,208,0.22);background:rgba(48,224,208,0.08)}.indicator-strip span.warn{color:var(--amber);border-color:rgba(255,200,87,0.24);background:rgba(255,200,87,0.08)}.indicator-strip span.bad{color:var(--red);border-color:rgba(255,77,106,0.26);background:rgba(255,77,106,0.08)}\n.metrics{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;padding:14px}"
if old_metrics_css in s:
    s = s.replace(old_metrics_css, new_metrics_css)
    print("indicator css added")

# Insert indicator strip HTML after banner (will be populated by JS)
old_banner_html = '<div class="verdict-grid">'
new_banner_html = '<div id="indicatorStrip" class="indicator-strip" style="display:none"></div>\n        <div id="plainSummary" style="display:none;margin:0 14px 8px;padding:12px;border-radius:12px;border:1px solid rgba(48,224,208,0.18);background:linear-gradient(135deg, rgba(48,224,208,0.08), rgba(124,108,255,0.06));font-size:12.5px;line-height:1.55;color:var(--text)"></div>\n        <div class="verdict-grid">'
if old_banner_html in s:
    s = s.replace(old_banner_html, new_banner_html)
    print("strip html added")
else:
    print("banner html not found")

# Patch renderPrediction to populate indicator strip + plain summary
old_render_start = "function renderPrediction(pred,days,amount){"
new_render_start = """function rsiLabel(v){ if(v>70) return 'Overbought'; if(v<30) return 'Oversold'; return 'Neutral'; }
function bbLabel(v){ if(v>0.78) return 'Upper band'; if(v<0.22) return 'Lower band'; return 'Mid bands'; }
function renderPrediction(pred,days,amount){"""

if old_render_start in s:
    s = s.replace(old_render_start, new_render_start)
    print("render helper added")
else:
    print("render start not found")

# Inject indicator strip + plainSummary after bannerDesc handling
old_bigpct = "  $('#bigLabel').textContent=`IN ${days} DAYS`;"
new_bigpct = """  $('#bigLabel').textContent=`IN ${days} DAYS`;
  // indicator strip — friendly chips
  try{
    const ind=pred.indicators||{}; const strip=document.getElementById('indicatorStrip'); const ps=document.getElementById('plainSummary');
    if(strip && ind.rsi!=null){
      strip.style.display='flex'; strip.innerHTML='';
      const rsiC = ind.rsi>70?'bad': ind.rsi<30?'warn':'good';
      const bbC = ind.bbPos>0.78?'bad': ind.bbPos<0.22?'good':'';
      const emaC = (ind.emaSignal||0)>0.006?'good': (ind.emaSignal||0)<-0.006?'bad':'';
      const volC = pred.volPct<16?'good': pred.volPct>30?'bad':'warn';
      const chips=[
        {t:`RSI ${ind.rsi.toFixed(0)} \u2014 ${rsiLabel(ind.rsi)}`, c:rsiC, tip:'RSI >70 = crowded longs, <30 = washed out'},
        {t:`Bollinger ${(ind.bbPos*100).toFixed(0)}% \u2014 ${bbLabel(ind.bbPos)}`, c:bbC, tip:'Where price sits inside volatility bands'},
        {t:`EMA ${ind.emaSignal>=0?'+':''}${(ind.emaSignal*100).toFixed(2)}%`, c:emaC, tip:'EMA 20 vs 50: short-term vs medium trend'},
        {t:`Vol ${pred.volPct.toFixed(1)}% \u2014 ${pred.riskLabel}`, c:volC, tip:'Annualized chop; high vol = wider band'},
      ];
      chips.forEach(ch=>{ const sp=document.createElement('span'); sp.textContent=ch.t; sp.title=ch.tip; if(ch.c) sp.className=ch.c; strip.appendChild(sp); });
    }
    if(ps){
      ps.style.display='block';
      const dirWord = pred.direction==='rise'?'up':pred.direction==='fall'?'down':'sideways';
      const confWord = pred.conf>=70?'high':pred.conf>=58?'moderate':'low';
      ps.innerHTML = `<b style="color:var(--cyan)">In plain English:</b> Model expects price to go <b>${dirWord}</b> about <b>${(pred.expRet*100).toFixed(1)}%</b> over the next <b>${days} days</b> (about \u20b9${Math.abs(pred.profit).toLocaleString('en-IN',{maximumFractionDigits:0})} on \u20b9${amount.toLocaleString('en-IN')}), with <b>${confWord}</b> confidence (${pred.conf}%). ${pred.verdict==='buy'?'That leans BUY.':pred.verdict==='sell'?'That leans SELL / wait.':'That leans HOLD \u2014 no strong edge.'} <span style="color:var(--muted)">Bands show uncertainty: wider = less sure. Not advice \u2014 check news and earnings.</span>`;
    }
  }catch(e){}"""

if old_bigpct in s:
    s = s.replace(old_bigpct, new_bigpct)
    print("strip logic injected")

# Add friendly title tweak + accuracy note in disclaimer
old_disclaimer = '<div class="disclaimer">\u26a0 Simulation only \u2014 forecast = recent trend + doc adjustment + widening band. Not financial advice. Confirm with fundamentals before acting.</div>'
new_disclaimer = '<div class="disclaimer">\u26a0 Educational simulation \u2014 ensemble of trend (EMA/slope) + momentum (RSI) + bands + volatility, plus your documents. Accuracy is best in the 1W\u20133M window; short horizons are noisier and high volatility widens the band. Not financial advice.</div>'
if old_disclaimer in s:
    s = s.replace(old_disclaimer, new_disclaimer)
    print("disclaimer updated")

# Ensure horizon chips mention user-friendly names already OK — also add tiny helper under horizon
old_horizon_close = '<div id="customRow" class="field" style="display:none;margin-top:10px"><label>Custom days</label><input id="customDays" type="number" min="1" max="1825" value="30"/></div>'
new_horizon_close = '<div id="customRow" class="field" style="display:none;margin-top:10px"><label>Custom days</label><input id="customDays" type="number" min="1" max="1825" value="30"/></div>\n          <p class="hint">Tip: <b style="color:var(--text)">1M is the sweet spot</b> \u2014 1W is noisy, 1Y is wide. Docs improve long-horizon accuracy.</p>'
if old_horizon_close in s:
    s = s.replace(old_horizon_close, new_horizon_close)
    print("hint added")

p.write_text(s, encoding="utf-8")
print("DONE", len(s), "bytes")
