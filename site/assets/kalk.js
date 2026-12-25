/* Money Trackrr – kalkulatory (v0.25). Źródło: docs/artykuly/kalk_src.js → site/assets/kalk.js (kopiuje kalk.py). */
(function(){
  'use strict';
  var EN=document.body.getAttribute('data-lang')==='en';
  var NF=new Intl.NumberFormat(EN?'en-GB':'pl-PL',{maximumFractionDigits:0});
  var NF2=new Intl.NumberFormat(EN?'en-GB':'pl-PL',{minimumFractionDigits:2,maximumFractionDigits:2});
  var NP=new Intl.NumberFormat(EN?'en-GB':'pl-PL',{maximumFractionDigits:1});
  var CUR=EN?' PLN':' zł';
  function zl(x){return NF.format(Math.round(x))+CUR;}
  function zl2(x){return NF2.format(x)+CUR;}
  function pct(x){return (Math.abs(x)>=1000?NF.format(x):NP.format(x))+'%';}
  function T(pl,en){return EN?en:pl;}
  function num(el){if(!el)return 0;var v=parseFloat(String(el.value).replace(/\s/g,'').replace(',','.'));return isFinite(v)?v:0;}
  function $(root,s){return root.querySelector(s);}
  function months(n){
    n=Math.round(n);var y=Math.floor(n/12),m=n%12,p=[];
    if(EN){if(y)p.push(y+(y===1?' year':' years'));if(m||!y)p.push(m+(m===1?' month':' months'));return p.join(' ');}
    function py(k){return k===1?'rok':(k%10>=2&&k%10<=4&&(k%100<10||k%100>=20))?'lata':'lat';}
    function pm(k){return k===1?'miesiąc':(k%10>=2&&k%10<=4&&(k%100<10||k%100>=20))?'miesiące':'miesięcy';}
    if(y)p.push(y+' '+py(y));if(m||!y)p.push(m+' '+pm(m));return p.join(' i ');
  }
  function seg(root,name,cb){
    var bs=root.querySelectorAll('[data-seg="'+name+'"] button');
    /* pigułka przepływa do wybranej opcji (tylko efekt, wybór działa też bez niej) */
    var box=root.querySelector('[data-seg="'+name+'"]'),pill=null;
    function glide(o){
      var n=box&&box.querySelector('button.on');if(!o||!n||o===n||!n.animate||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
      if(pill)pill.remove();box.style.position='relative';pill=document.createElement('i');pill.setAttribute('aria-hidden','true');
      pill.style.cssText='position:absolute;left:0;top:0;border-radius:11px;background:var(--blue);z-index:0;pointer-events:none';box.appendChild(pill);
      function f(e){return {transform:'translate('+e.offsetLeft+'px,'+e.offsetTop+'px)',width:e.offsetWidth+'px',height:e.offsetHeight+'px'};}
      Array.prototype.forEach.call(bs,function(b){b.style.position='relative';b.style.zIndex=1;});n.style.background='transparent';n.style.borderColor='transparent';
      var p=pill;p.animate([f(o),f(n)],{duration:360,easing:'cubic-bezier(.3,.9,.3,1.12)'}).onfinish=function(){p.remove();if(pill===p)pill=null;Array.prototype.forEach.call(bs,function(b){b.style.background='';b.style.borderColor='';});};
    }
    Array.prototype.forEach.call(bs,function(b){b.addEventListener('click',function(){
      var was=box.querySelector('button.on');Array.prototype.forEach.call(bs,function(x){x.style.background='';x.style.borderColor='';x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false');});glide(was);cb();});});
    return function(){var on=root.querySelector('[data-seg="'+name+'"] button.on');return on?on.getAttribute('data-v'):null;};
  }
  function bar(parts){ /* [{v,cls,label}] */
    var s=0;parts.forEach(function(p){s+=Math.max(0,p.v);});if(s<=0)return '';
    return '<div class="kc-bar">'+parts.map(function(p){var w=Math.max(0,p.v)/s*100;return '<i class="'+p.cls+'" style="width:'+w.toFixed(2)+'%" title="'+p.label+'"></i>';}).join('')+'</div>'+
      '<div class="kc-legend">'+parts.map(function(p){return '<span><i class="'+p.cls+'"></i>'+p.label+'</span>';}).join('')+'</div>';
  }
  function chart(series,labels){ /* series: [{pts:[...], cls}] wartości od miesiąca 0 */
    var W=600,H=200,P=6,n=series[0].pts.length-1;if(n<1)return '';
    var max=0;series.forEach(function(s){s.pts.forEach(function(v){if(v>max)max=v;});});if(max<=0)return '';
    function xy(i,v){return (P+(W-2*P)*i/n).toFixed(1)+','+(H-P-(H-2*P)*v/max).toFixed(1);}
    var out='<svg class="kc-chart" viewBox="0 0 '+W+' '+H+'" preserveAspectRatio="none" role="img" aria-label="'+labels+'">';
    series.forEach(function(s){
      var step=Math.max(1,Math.floor(n/150)),pts=[];
      for(var i=0;i<=n;i+=step)pts.push(xy(i,s.pts[i]));if((n%step)!==0)pts.push(xy(n,s.pts[n]));
      if(s.fill)out+='<polygon class="'+s.cls+'-f" points="'+xy(0,0)+' '+pts.join(' ')+' '+xy(n,0)+'"/>';
      out+='<polyline class="'+s.cls+'" points="'+pts.join(' ')+'"/>';
    });
    return out+'</svg>';
  }
  function row(k,v,cls){return '<div class="kc-row'+(cls?' '+cls:'')+'"><span>'+k+'</span><b>'+v+'</b></div>';}

  /* ---------- 1. rata kredytu ---------- */
  function loan(root){
    var type=seg(root,'type',run);
    var inA=$(root,'[name=amount]'),inY=$(root,'[name=years]'),inR=$(root,'[name=rate]'),out=$(root,'.kc-out'),tbl=$(root,'.kc-table');
    function sched(A,n,r,eq){
      var P=eq?(r>0?A*r/(1-Math.pow(1+r,-n)):A/n):0,c=A/n,bal=A,rows=[],yr={cap:0,int:0},first=0,last=0,totI=0;
      for(var m=1;m<=n;m++){
        var it=bal*r,cp=eq?P-it:c,pay=cp+it;if(m===1)first=pay;if(m===n)last=pay;
        bal-=cp;totI+=it;yr.cap+=cp;yr.int+=it;
        if(m%12===0||m===n){rows.push({y:Math.ceil(m/12),cap:yr.cap,int:yr.int,bal:Math.max(0,bal)});yr={cap:0,int:0};}
      }
      return {first:first,last:last,int:totI,rows:rows};
    }
    function run(){
      var A=num(inA),Y=num(inY),R=num(inR),eq=type()!=='dec';
      if(A<=0||Y<=0||R<0||Y>50){out.innerHTML='<p class="kc-warn">'+T('Wpisz kwotę, okres (do 50 lat) i oprocentowanie.','Enter the amount, term (up to 50 years) and interest rate.')+'</p>';tbl.innerHTML='';return;}
      var n=Math.round(Y*12),r=R/100/12,s=sched(A,n,r,eq),s2=sched(A,n,(R+1)/100/12,eq);
      var h='<div class="kc-big"><small>'+(eq?T('Miesięczna rata','Monthly payment'):T('Pierwsza rata','First payment'))+'</small><b>'+zl(s.first)+'</b>'+
        (eq?'':'<small>'+T('ostatnia rata: ','last payment: ')+zl(s.last)+'</small>')+'</div>';
      h+=row(T('Kwota kredytu','Loan amount'),zl(A))+row(T('Odsetki łącznie','Total interest'),zl(s.int),'neg')+row(T('Do oddania razem','Total to repay'),zl(A+s.int));
      h+=bar([{v:A,cls:'b-cap',label:T('kapitał','principal')},{v:s.int,cls:'b-int',label:T('odsetki','interest')}]);
      h+='<p class="kc-note">'+T('Gdyby oprocentowanie wzrosło o 1 punkt procentowy, ','If the rate went up by 1 percentage point, ')+
        (eq?T('rata wyniosłaby ','the payment would be ')+'<b>'+zl(s2.first)+'</b> (+'+zl(s2.first-s.first)+T(' miesięcznie)',' a month)'):
            T('pierwsza rata wyniosłaby ','the first payment would be ')+'<b>'+zl(s2.first)+'</b>')+'.</p>';
      out.innerHTML=h;
      var t='<table><thead><tr><th>'+T('Rok','Year')+'</th><th>'+T('Spłacony kapitał','Principal paid')+'</th><th>'+T('Odsetki','Interest')+'</th><th>'+T('Zostało do spłaty','Balance left')+'</th></tr></thead><tbody>';
      s.rows.forEach(function(x){t+='<tr><td>'+x.y+'</td><td>'+zl(x.cap)+'</td><td>'+zl(x.int)+'</td><td>'+zl(x.bal)+'</td></tr>';});
      tbl.innerHTML=t+'</tbody></table>';
    }
    [inA,inY,inR].forEach(function(i){i.addEventListener('input',run);});run();
  }

  /* ---------- 2. cel oszczędnościowy ---------- */
  function save(root){
    var mode=seg(root,'mode',function(){sync();run();});
    var inT=$(root,'[name=target]'),inH=$(root,'[name=have]'),inN=$(root,'[name=months]'),inD=$(root,'[name=deposit]'),inR=$(root,'[name=rate]'),inB=$(root,'[name=belka]'),out=$(root,'.kc-out');
    function sync(){var m=mode();root.querySelector('.f-months').hidden=m!=='need';root.querySelector('.f-deposit').hidden=m!=='time';}
    function run(){
      var Tg=num(inT),H=Math.max(0,num(inH)),R=Math.max(0,num(inR)),i=R/100*(inB.checked?0.81:1)/12,m=mode(),h='';
      if(Tg<=0){out.innerHTML='<p class="kc-warn">'+T('Wpisz kwotę celu.','Enter your goal amount.')+'</p>';return;}
      if(H>=Tg){out.innerHTML='<div class="kc-big ok"><small>'+T('Gratulacje!','Congratulations!')+'</small><b>'+T('Cel osiągnięty 🎉','Goal reached 🎉')+'</b></div>';return;}
      var N,D;
      if(m==='need'){
        N=Math.round(num(inN));if(N<=0||N>600){out.innerHTML='<p class="kc-warn">'+T('Wpisz liczbę miesięcy (1–600).','Enter the number of months (1–600).')+'</p>';return;}
        var g=Math.pow(1+i,N);D=i>0?(Tg-H*g)*i/(g-1):(Tg-H)/N;if(D<0)D=0;
        h='<div class="kc-big"><small>'+T('Odkładaj co miesiąc','Save every month')+'</small><b>'+zl(Math.ceil(D))+'</b><small>'+T('przez ','for ')+months(N)+'</small></div>';
      }else{
        D=num(inD);if(D<=0){out.innerHTML='<p class="kc-warn">'+T('Wpisz miesięczną wpłatę.','Enter your monthly deposit.')+'</p>';return;}
        var b=H;N=0;while(b<Tg&&N<1200){b=b*(1+i)+D;N++;}
        if(N>=1200){out.innerHTML='<p class="kc-warn">'+T('Przy tej wpłacie cel jest poza zasięgiem 100 lat – zwiększ wpłatę.','At this deposit the goal is over 100 years away – increase the deposit.')+'</p>';return;}
        h='<div class="kc-big"><small>'+T('Cel osiągniesz za','You will reach the goal in')+'</small><b>'+months(N)+'</b><small>'+T('wpłacając ','saving ')+zl(D)+T(' miesięcznie',' a month')+'</small></div>';
      }
      var bal=[H],dep=[H],bb=H,dd=H;for(var k=1;k<=N;k++){bb=bb*(1+i)+D;dd+=D;bal.push(bb);dep.push(dd);}
      var paid=H+D*N,earned=Math.max(0,bb-paid);
      h+=row(T('Wpłacisz łącznie','You pay in')+(H?T(' (z tym, co masz)',' (incl. what you have)'):''),zl(paid))+row(T('Odsetki po podatku','Interest after tax'),zl(earned),'pos')+row(T('Na koniec będziesz mieć','Final balance'),zl(bb));
      h+=chart([{pts:bal,cls:'l-bal',fill:true},{pts:dep,cls:'l-dep'}],T('Wykres oszczędności','Savings chart'));
      h+='<div class="kc-legend"><span><i class="b-bal"></i>'+T('saldo z odsetkami','balance with interest')+'</span><span><i class="b-dep"></i>'+T('same wpłaty','deposits only')+'</span></div>';
      if(R>0)h+='<p class="kc-note">'+T('Liczymy z kapitalizacją miesięczną','Calculated with monthly compounding')+(inB.checked?T(' i 19% podatku Belki od odsetek (w przybliżeniu).',' and 19% Polish capital gains tax on interest (approximation).'):'.')+'</p>';
      out.innerHTML=h;
    }
    [inT,inH,inN,inD,inR].forEach(function(x){x.addEventListener('input',run);});inB.addEventListener('change',run);sync();run();
  }

  /* ---------- 3. koszt pożyczki / RRSO ---------- */
  var MAX_INT=14.5; /* odsetki maksymalne: 2 × (stopa ref. NBP 3,75% + 3,5 p.p.), stan na grudzień 2026 */
  function cost(root){
    var mode=seg(root,'mode',function(){sync();run();});
    var inK=$(root,'[name=amount]'),inS=$(root,'[name=repay]'),inD=$(root,'[name=days]'),inI=$(root,'[name=inst]'),inN=$(root,'[name=count]'),out=$(root,'.kc-out');
    function sync(){var m=mode();root.querySelector('.f-once').hidden=m!=='once';root.querySelector('.f-inst').hidden=m!=='inst';}
    function run(){
      var K=num(inK),m=mode(),S,d,apr;
      if(K<=0){out.innerHTML='<p class="kc-warn">'+T('Wpisz kwotę, którą dostajesz na konto.','Enter the amount you receive.')+'</p>';return;}
      if(m==='once'){
        S=num(inS);d=Math.round(num(inD));
        if(S<=0||d<=0){out.innerHTML='<p class="kc-warn">'+T('Wpisz kwotę do oddania i liczbę dni.','Enter the amount to repay and the number of days.')+'</p>';return;}
        apr=(Math.pow(S/K,365/d)-1)*100;
      }else{
        var R=num(inI),n=Math.round(num(inN));
        if(R<=0||n<=0){out.innerHTML='<p class="kc-warn">'+T('Wpisz ratę i liczbę rat.','Enter the instalment and number of instalments.')+'</p>';return;}
        S=R*n;d=Math.round(n*365/12);
        var lo=0,hi=10,f=function(i){return R*(1-Math.pow(1+i,-n))/i-K;};
        if(S<=K){apr=0;}else{for(var k=0;k<200;k++){var mid=(lo+hi)/2;if(f(mid)>0)lo=mid;else hi=mid;}apr=(Math.pow(1+lo,12)-1)*100;}
      }
      var C=S-K,perDay=C/d,h='';
      h='<div class="kc-big'+(apr>100?' bad':'')+'"><small>'+T('RRSO (rzeczywista roczna stopa)','APR (annual percentage rate)')+'</small><b>'+(apr>100000?'> 100 000%':pct(apr))+'</b><small>'+T('w przybliżeniu','approximate')+'</small></div>';
      h+=row(T('Dostajesz','You receive'),zl(K))+row(T('Oddajesz','You repay'),zl(S))+row(T('Całkowity koszt','Total cost'),zl(C)+' ('+pct(C/K*100)+')','neg')+row(T('Koszt na każdy dzień','Cost per day'),zl2(perDay));
      h+=bar([{v:K,cls:'b-cap',label:T('pożyczona kwota','amount borrowed')},{v:C,cls:'b-int',label:T('koszt pożyczki','cost of the loan')}]);
      /* limity ustawowe (art. 36a ustawy o kredycie konsumenckim + odsetki maksymalne) */
      var mpkk=d<30?0.05*K:Math.min(0.1*K+0.1*K*d/365,0.45*K),mi=K*MAX_INT/100*d/365,lim=mpkk+mi;
      if(C>lim*1.02){
        h+='<div class="kc-alert">⚠️ '+T('Ten koszt wygląda na wyższy niż pozwalają limity ustawowe dla takiej kwoty i okresu (ok. ','This cost looks higher than the legal limits for this amount and term allow (about ')+zl(lim)+
          T('). Sprawdź umowę i formularz informacyjny. W razie wątpliwości możesz zwrócić się do Rzecznika Finansowego albo miejskiego/powiatowego rzecznika konsumentów.',
            '). Check the agreement and the information form. If in doubt, contact the Financial Ombudsman or your local consumer ombudsman.')+'</div>';
      }else{
        h+='<p class="kc-note">'+T('Górny limit kosztów dla takiej pożyczki (koszty pozaodsetkowe + odsetki maksymalne) to ok. ','The legal cost ceiling for such a loan (non-interest costs + maximum interest) is about ')+'<b>'+zl(lim)+'</b>.</p>';
      }
      var bank=K*(Math.pow(1.12,d/365)-1);
      h+='<p class="kc-note">'+T('Dla porównania: przy RRSO 12% (typowy kredyt gotówkowy w banku) ta sama kwota na ten sam czas kosztowałaby ok. ','For comparison: at a 12% APR (a typical bank cash loan) the same amount for the same time would cost about ')+'<b>'+zl(bank)+'</b>.</p>';
      out.innerHTML=h;
    }
    [inK,inS,inD,inI,inN].forEach(function(x){x.addEventListener('input',run);});sync();run();
  }

  /* ---------- 4. poduszka finansowa ---------- */
  function fund(root){
    var lvl=seg(root,'lvl',run);
    var ins=root.querySelectorAll('.f-exp input'),inH=$(root,'[name=have]'),inM=$(root,'[name=monthly]'),out=$(root,'.kc-out'),sumEl=$(root,'.kc-sum');
    function run(){
      var E=0;Array.prototype.forEach.call(ins,function(x){E+=Math.max(0,num(x));});
      sumEl.textContent=zl(E);
      var k=parseInt(lvl()||'6',10),Tg=E*k,H=Math.max(0,num(inH)),M=Math.max(0,num(inM)),miss=Math.max(0,Tg-H);
      if(E<=0){out.innerHTML='<p class="kc-warn">'+T('Wpisz swoje miesięczne niezbędne wydatki.','Enter your essential monthly expenses.')+'</p>';return;}
      var p=Math.min(100,H/Tg*100),h='<div class="kc-big"><small>'+T('Twoja poduszka finansowa','Your emergency fund')+' ('+k+T(' mies.',' mo.')+')</small><b>'+zl(Tg)+'</b></div>';
      h+='<div class="kc-prog"><i style="width:'+p.toFixed(1)+'%"></i></div><div class="kc-progl">'+T('Masz ','You have ')+zl(H)+' · '+NP.format(p)+'%</div>';
      h+=row(T('Brakuje','Still missing'),zl(miss),miss>0?'neg':'pos');
      h+=row(T('Starczy Ci teraz na','Your savings last'),months(Math.floor(H/E))+T(' bez dochodu',' without income'));
      if(miss>0)h+=row(T('Uzbierasz ją za','You will have it in'),M>0?months(Math.ceil(miss/M)):'—');
      else h+='<p class="kc-note ok">'+T('Masz pełną poduszkę 🎉 Nadwyżkę możesz przeznaczyć na cele długoterminowe.','Your fund is complete 🎉 Any surplus can go towards long-term goals.')+'</p>';
      out.innerHTML=h;
    }
    Array.prototype.forEach.call(ins,function(x){x.addEventListener('input',run);});[inH,inM].forEach(function(x){x.addEventListener('input',run);});run();
  }

  /* ---------- 5. OKI / IKE / IKZE ----------
   * Te same wzory są w kalk.py (oki_cmp). Limity i stawki na 2027 r. – zaktualizować co roku. */
  var LIM={ike:30099,ikze:12039.6},OKI1=0.0085,OKI2=0.0071; /* 2027: 0,85% (art. 43); dalej 19% stopy ref. NBP – założenie 3,75% */
  function okiCmp(o){ /* {start,monthly,years,rate,safe,pit} → {plain,oki,ike,ikze,paid,okiTax,relief} */
    var r=o.rate/100/12,n=Math.round(o.years*12),free=o.safe?25000:100000;
    function run(limit){ /* wpłaty na konto z limitem rocznym, nadwyżka na zwykły rachunek */
      var acc=0,out=0,outPaid=0,inPaid=0,room=limit,left=o.start,rel=0;
      for(var m=0;m<n;m++){
        if(m%12===0)room=limit;
        var d=o.monthly+left;left=0;var a=Math.min(d,room);room-=a;inPaid+=a;rel+=a*o.pit/100;
        acc=(acc+a)*(1+r);out=(out+d-a)*(1+(o.safe?r*0.81:r));outPaid+=d-a;
      }
      return {acc:acc,out:o.safe?out:out-Math.max(0,out-outPaid)*0.19,rel:rel};
    }
    var pl=run(0),ik=run(LIM.ike),iz=run(LIM.ikze),b=o.start,tax=0,due=0;
    for(var y=0;y<o.years;y++){
      var sum=0;
      for(var m=0;m<12;m++){b=(b+o.monthly)*(1+r);sum+=b;if(m===4){b-=due;tax+=due;due=0;}}
      due=Math.max(0,sum/12-free)*(y===0?OKI1:OKI2);
    }
    b-=due;tax+=due;
    return {plain:pl.out,oki:b,ike:ik.acc+ik.out,ikze:iz.acc*0.9+iz.out+iz.rel,paid:o.start+o.monthly*n,okiTax:tax,relief:iz.rel,ikzeTax:iz.acc*0.1};
  }
  function oki(root){
    var typ=seg(root,'type',run),pit=seg(root,'pit',run),lock=seg(root,'lock',run);
    var a=$(root,'[name=start]'),b=$(root,'[name=monthly]'),c=$(root,'[name=years]'),d=$(root,'[name=rate]'),out=$(root,'.kc-out');
    function run(){
      var Y=Math.round(num(c)),st=Math.max(0,num(a)),mo=Math.max(0,num(b)),R=num(d);
      if(Y<1||Y>45||st+mo<=0||R<0||R>30){out.innerHTML='<p class="kc-warn">'+T('Wpisz wpłaty, liczbę lat (1–45) i zysk roczny (0–30%).','Enter your deposits, number of years (1–45) and annual return (0–30%).')+'</p>';return;}
      var x=okiCmp({start:st,monthly:mo,years:Y,rate:R,safe:typ()==='safe',pit:parseFloat(pit())}),free=lock()==='no';
      var L=[['oki','OKI',x.oki,T('wypłata kiedy chcesz','withdraw any time'),true],['ike','IKE',x.ike,T('korzyść po 60. roku życia','benefit after age 60'),!free],['ikze','IKZE',x.ikze,T('korzyść po 65. roku życia','benefit after age 65'),!free],['plain',T('Zwykłe konto','Ordinary account'),x.plain,T('z podatkiem Belki','with capital gains tax'),true]];
      var ok=L.filter(function(i){return i[4];}).sort(function(p,q){return q[2]-p[2];}),best=ok[0],mx=Math.max(x.oki,x.ike,x.ikze,x.plain);
      if(best[2]-x.plain<1)best=L[3];
      var h='<div class="kc-big ok"><small>'+T('Najwięcej zostaje na:','You keep the most with:')+'</small><b>'+best[1]+'</b><small>'+zl(best[2])+(best[0]!=='plain'?' · '+T('o ','')+zl(best[2]-x.plain)+T(' więcej niż na zwykłym koncie',' more than an ordinary account'):'')+'</small></div>';
      L.slice().sort(function(p,q){return q[2]-p[2];}).forEach(function(i){
        h+='<div class="kc-cmp'+(i[4]?'':' off')+(i===best?' top':'')+'"><div><b>'+i[1]+'</b><span>'+zl(i[2])+'</span></div><div class="kc-prog"><i style="width:'+(i[2]/mx*100).toFixed(1)+'%"></i></div><small>'+(i[4]?i[3]:T('odpada: pieniądze potrzebne przed emeryturą','ruled out: you need the money before retirement'))+'</small></div>';});
      h+=row(T('Wpłacisz łącznie','You pay in'),zl(x.paid))+row(T('Podatek na OKI','Tax in OKI'),zl(x.okiTax),x.okiTax>0?'neg':'')+row(T('Zwroty z PIT dzięki IKZE','Income-tax refunds from IKZE'),zl(x.relief),x.relief>0?'pos':'');
      var over=[];if(mo*12>LIM.ikze)over.push('IKZE ('+zl2(LIM.ikze)+')');if(mo*12>LIM.ike)over.push('IKE ('+zl(LIM.ike)+')');
      if(over.length)h+='<p class="kc-note">'+T('Wpłacasz rocznie więcej niż limit: ','You pay in more per year than the limit: ')+over.join(', ')+T('. Nadwyżkę liczymy na zwykłym koncie.','. The excess is calculated on an ordinary account.')+'</p>';
      out.innerHTML=h;
    }
    [a,b,c,d].forEach(function(i){i.addEventListener('input',run);});run();
  }

  var MAP={loan:loan,save:save,cost:cost,fund:fund,oki:oki};
  Array.prototype.forEach.call(document.querySelectorAll('[data-calc]'),function(el){var f=MAP[el.getAttribute('data-calc')];if(f)f(el);});
  Array.prototype.forEach.call(document.querySelectorAll('.kc form'),function(f){f.addEventListener('submit',function(e){e.preventDefault();});});
})();
