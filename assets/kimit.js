/* Kimit tud? — klienst réteg */
(function(){
"use strict";
var NYELV=document.documentElement.getAttribute('lang')||'hu';
var ELT=NYELV==='hu'?'':'/'+NYELV;
var UT='/assets/';
var $=function(s,c){return (c||document).querySelector(s)};
var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
function kulf(m){ try{return window.localStorage.getItem(m)}catch(e){return null} }
function kulr(m,v){ try{window.localStorage.setItem(m,v)}catch(e){} }

/* ---------- Téma ---------- */
var temaGomb=$('.tema-valt');
if(temaGomb){
  temaGomb.addEventListener('click',function(){
    var uj=document.documentElement.getAttribute('data-tema')==='sotet'?'vilagos':'sotet';
    document.documentElement.setAttribute('data-tema',uj); kulr('kt-tema',uj);
  });
  var mentett=kulf('kt-tema'); if(mentett){document.documentElement.setAttribute('data-tema',mentett);}
}

/* ---------- Mobil menü ---------- */
var nyit=$('.nav-nyit');
if(nyit){nyit.addEventListener('click',function(){
  var linkek=$('#nav-linkek'), nyitva=linkek.classList.toggle('nyitva');
  nyit.setAttribute('aria-expanded',nyitva?'true':'false');
});}

/* ---------- Ticker: szünet ---------- */
var tk=$('[data-ticker]');
if(tk){var gomb=$('.ticker-pause',tk);gomb.addEventListener('click',function(){
  var szunet=tk.classList.toggle('szunet');gomb.setAttribute('aria-label',szunet?'Pulzus folytatása':'Pulzus megállítása');});}

/* ---------- Korosztály-szűrő ---------- */
var sav=$('.age-bar');
function korFilter(kor){
  kulr('kt-kor',kor||'');
  $$('[data-age]').forEach(function(k){
    if(!kor){k.style.display='';return;}
    var tages=(k.getAttribute('data-age')||'').split(/\s+/);
    k.style.display=tages.indexOf(kor)>-1?'':'none';
  });
  $$('.age-pill').forEach(function(p){p.setAttribute('aria-pressed',p.getAttribute('data-age')===kor?'true':'false');});
}
if(sav){
  sav.addEventListener('click',function(e){
    var t=e.target;
    if(t.classList.contains('age-pill')){korFilter(t.getAttribute('data-age'));}
    else if(t.classList.contains('age-reset')){korFilter('');}
  });
  var k=kulf('kt-kor'); if(k){korFilter(k);}
}

/* ---------- Gyorsteszt ---------- */
$$('.quiz-kerdes').forEach(function(q){
  var jo=parseInt(q.getAttribute('data-v'),10);
  q.addEventListener('change',function(e){
    var valasztott=e.target; if(!valasztott||valasztott.type!=='radio')return;
    $$('.quiz-opcio',q).forEach(function(o){
      o.classList.remove('jo','hibas');
      var input=$('input',o), ertek=parseInt(input.value,10);
      if(ertek===jo){o.classList.add('jo');}
      else if(valasztott===input){o.classList.add('hibas');}
    });
    var ered=$('.quiz-eredmeny',q), helyes=valasztott.parentElement.classList.contains('jo');
    var magy=$('input[value="'+jo+'"]',q);
    ered.textContent=helyes?'✓ Helyes! '+((magy&&magy.closest('.quiz-opcio').textContent.trim())?'':''):'✗ Nem egészen — próbáld újra.';
    ered.className='quiz-eredmeny '+(helyes?'jo':'hibas');
    if(helyes){ered.textContent='✓ Helyes!'+(q.getAttribute('data-magy')?'':'');}
  });
});
/* összesített gyorsteszt-eredmény */
var quizSzul=$('.gyorststert')||$('.gyorsteszt');
if(quizSzul){
  var kerd=$$('.quiz-kerdes',quizSzul), ered=$('.gyorsteszt-eredmeny',quizSzul);
  if(kerd.length&&ered){
    quizSzul.addEventListener('change',function(){
      var jo=0;kerd.forEach(function(q){
        var val=$('input:checked',q);
        if(val&&parseInt(val.value,10)===parseInt(q.getAttribute('data-v'),10))jo++;
      });
      if(jo===kerd.length){ered.textContent='✓ Minden válasz helyes ('+kerd.length+'/'+kerd.length+'). A leckét megjelölheted „Megcsináltam”-mal.';ered.style.color='var(--siker)';}
      else if($$('input:checked',quizSzul).length===kerd.length){ered.textContent='Eddig '+jo+'/'+kerd.length+' helyes — görgetd vissza a pirosakat.';ered.style.color='var(--veszely)';}
    });
  }
}

/* ---------- Lecke-kész jelölés + modul-progressz ---------- */
function keszList(){ try{return JSON.parse(kulf('kt-kesz')||'[]')}catch(e){return[]} }
function keszMent(l){kulr('kt-kesz',JSON.stringify(l));}
function progresszFrissit(){
  var kesz=keszList();
  $$('.mod-progress').forEach(function(mp){
    var mid=mp.getAttribute('data-modul'), ossz=0, jo=0;
    $$('[data-lesson]').forEach(function(k){if(k.getAttribute('data-modul')===mid)ossz++;});
    /* a modul oldalon a leckék adatai a DOM-ban: data-lesson + szülő-modul */
    var gombok=$$('.kesz-gomb');
    /* egyszerűbb: a modul-időhöz tartozó leckéket a build helyezi a data-leckek attribútumba a modul oldalon */
    var lista=mp.closest('[data-leckek-'+mid+']')||mp.closest('[data-modul-leckek]');
    if(lista){try{var ids=JSON.parse(lista.getAttribute('data-modul-leckek'));ossz=ids.length;jo=ids.filter(function(x){return kesz.indexOf(x)>-1}).length;}catch(e){}}
    var szaz=ossz?Math.round(100*jo/ossz):0;
    $('.mod-progress-bar',mp).style.width=szaz+'%';
    $('.mod-progress-szoveg',mp).textContent=jo+'/'+ossz;
  });
  /* fejléc-kész jelölés */
  $$('[data-kesz]').forEach(function(jel){
    var id=jel.getAttribute('data-kesz');
    jel.textContent=kesz.indexOf(id)>-1?'✓':'○';
  });
  var g=$('.kesz-gomb');
  if(g){var id=g.getAttribute('data-lesson'), van=kesz.indexOf(id)>-1;
    g.classList.toggle('kesz',van);g.textContent=van?'Megcsináltam ✓':'Megcsináltam ✓';
    $('.kesz-uzenet').textContent=van?'Szép! Ez a lecke bekerült a haladásodba.':'';
  }
}
$$('.kesz-gomb').forEach(function(g){g.addEventListener('click',function(){
  var id=g.getAttribute('data-lesson'),l=keszList(),i=l.indexOf(id);
  if(i>-1){l.splice(i,1);g.classList.remove('kesz');}
  else{l.push(id);g.classList.add('kesz');}
  keszMent(l);progresszFrissit();
});});
progresszFrissit();

/* ---------- Keresés (Ctrl+K) ---------- */
var reteg=$('[data-kereso]'),mezo=$('.kereso-mezo'),ered=$('.kereso-eredmeny'),index=null;
function indexBetolt(){
  if(index)return Promise.resolve(index);
  return fetch('/assets/search-index-'+NYELV+'.json').then(function(r){return r.json()}).then(function(d){index=d;return index;}).catch(function(){return [];});
}
function keres(q){
  var t=q.trim().toLowerCase(); if(t.length<2){ered.innerHTML='<p class="kicsi" style="padding:.8rem">Írj legalább két betűt…</p>';return;}
  var talal=index.filter(function(x){return (x.t+' '+x.d).toLowerCase().indexOf(t)>-1}).slice(0,9);
  ered.innerHTML=talal.length?talal.map(function(x){
    var kiemelt=x.t.replace(new RegExp('('+q.trim().replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<em>$1</em>');
    return '<a class="kereso-talalat" href="'+x.u+'"><span class="kt-cim">'+kiemelt+'</span><span class="kt-leiras">'+x.d.slice(0,110)+'…</span></a>';
  }).join(''):'<p class="kicsi" style="padding:.8rem">Nincs találat erre: „'+q+'”</p>';
}
document.addEventListener('keydown',function(e){
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();reteg.hidden=false;mezo.focus();indexBetolt();}
  if(e.key==='Escape'&&!reteg.hidden){reteg.hidden=true;}
});
var kn=$('.kereso-nyit');
if(kn){kn.addEventListener('click',function(){reteg.hidden=false;mezo.focus();indexBetolt();});}
if(reteg){reteg.addEventListener('click',function(e){if(e.target===reteg)reteg.hidden=true;});}
if(mezo){mezo.addEventListener('input',function(){indexBetolt().then(function(){keres(mezo.value)});});}

/* ---------- Élő hírfrissítés (nemzetközi → magyar) ---------- */
var elevo=$('[data-elevo-hirek]');
if(elevo){
  var FEEDS=[
    {nev:'The Verge – AI',url:'https://www.theverge.com/rss/ai/index.xml'},
    {nev:'TechCrunch – AI',url:'https://techcrunch.com/category/artificial-intelligence/feed/'},
    {nev:'VentureBeat – AI',url:'https://venturebeat.com/category/ai/feed/'}
  ];
  function fordit(szoveg){
    var u='https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=hu&dt=t&q='+encodeURIComponent(szoveg);
    return fetch(u).then(function(r){return r.json()}).then(function(d){
      return (d&&d[0]&&d[0].map(function(x){return x[0]}).join(''))||szoveg;
    });
  }
  function tetszetes(url){
    return fetch('https://api.allorigins.win/raw?url='+encodeURIComponent(url)).then(function(r){return r.text()});
  }
  function cim(xml){
    var t=xml.match(/<item>([\s\S]*?)<\/item>|<entry>([\s\S]*?)<\/entry>/g)||[];
    return t.slice(0,3).map(function(e){
      var c=(e.match(/<title>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?<\/title>/)||[])[1]||'';
      var l=(e.match(/<link>([\s\S]*?)<\/link>/)||[])[1]||'';
      return {cim:c.replace(/<[^>]+>/g,'').trim(),link:l.trim()};
    }).filter(function(x){return x.cim});
  }
  Promise.all(FEEDS.map(function(f){
    return tetszetes(f.url).then(function(xml){
      return cim(xml).map(function(x){return {forras:f.nev,cim:x.cim,link:x.link}});
    }).catch(function(){return [];});
  })).then(function(tomb){
    var osszes=[].concat.apply([],tomb).slice(0,6);
    if(!osszes.length){elevo.innerHTML='<p class="kicsi">Az élő frissítés most nem érhető el — a fenti szerkesztői kiadás naprakész.</p>';return;}
    var dobozok=osszes.map(function(x,i){
      return '<div class="news-kivonat"><article class="news-item"><div class="news-fej">'
        +'<span class="badge badge-kat">Élő</span><span class="news-forras">'+x.forras+'</span></div>'
        +'<h3 class="news-cim"><a href="'+x.link+'" target="_blank" rel="noopener">'+x.cim+'</a></h3>'
        +'<p class="news-osszefoglalas" data-i="'+i+'">Fordítás…</p></article></div>';
    }).join('');
    elevo.innerHTML=dobozok;
    osszes.forEach(function(x,i){
      fordit(x.cim).then(function(hu){
        var cel=elevo.querySelector('[data-i="'+i+'"]');
        if(cel)cel.textContent='🇭🇺 '+hu;
      });
    });
  }).catch(function(){
    elevo.innerHTML='<p class="kicsi">Az élő frissítés most nem érhető el.</p>';
  });
}
})();

/* ================= Bővítés (2026-11-29) ================= */
(function(){
"use strict";
var NYELV=document.documentElement.getAttribute('lang')||'hu';
var ELT=NYELV==='hu'?'':'/'+NYELV;
var UT='/assets/';
var $=function(s,c){return (c||document).querySelector(s)};
var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
function kulf(m){ try{return window.localStorage.getItem(m)}catch(e){return null} }
function kulr(m,v){ try{window.localStorage.setItem(m,v)}catch(e){} }
function jl(m){ try{return JSON.parse(kulf(m)||'null')}catch(e){return null} }

/* ---------- Utolsó lecke emlékezése (Folytatás) ---------- */
var leckeFej=$('.lecke-cim');
if(leckeFej&&document.querySelector('[data-lesson]')){
  var id=document.querySelector('[data-lesson]').getAttribute('data-lesson');
  kulr('kt-utolso',JSON.stringify({id:id,t:leckeFej.textContent.trim(),u:location.pathname}));
}
var foly=$('[data-folytatas]');
if(foly){
  var ut=jl('kt-utolso');
  if(ut){foly.removeAttribute('hidden');
    var cim=document.querySelector('[data-folytatas-cim]');if(cim)cim.textContent=ut.t;
    var lino=document.querySelector('[data-folytatas-link]');if(lino)lino.setAttribute('href',ut.u);
  }
}

/* ---------- MI-tudáspróba ---------- */
var diagBox=document.querySelector('[data-diag]');
if(diagBox){
  document.addEventListener('change',function(e){
    if(!e.target.matches('[data-diag] input'))return;
    var kerd=$$('[data-diag]'), valaszolt=$$('[data-diag] input:checked').length;
    if(valaszolt===kerd.length){
      var pont={};
      $$('[data-diag]').forEach(function(q){
        var val=$('input:checked',q); if(!val)return;
        if(parseInt(val.value,10)===parseInt(q.getAttribute('data-v'),10)){
          var m=val.getAttribute('data-mod');pont[m]=(pont[m]||0)+1;
        }
      });
      var ered=$('.diag-eredmeny');if(ered)ered.removeAttribute('hidden');
      /* pontszámok a sorokba */
      $$('[data-mod] .diag-pont').forEach(function(sor){
        var mid=sor.closest('[data-mod]').getAttribute('data-mod');
        sor.textContent=(pont[mid]||0)+' helyes';
      });
      var legjobb=null, max=0;
      Object.keys(pont).forEach(function(m){ if(pont[m]>max){max=pont[m];legjobb=m;} });
      var a=$('[data-diag-ajanlas]');
      if(a&&legjobb){
        fetch('/assets/modulok.json').then(function(r){return r.json()}).then(function(mapa){
          var cim=(mapa[legjobb]&&mapa[legjobb].cim)||legjobb;
          a.textContent=cim+' — '+max+' helyes válaszod volt ebben.';
          a.setAttribute('href','/tananyag/'+legjobb+'/');
        });
      }
      document.querySelector('.diag-eredmeny').scrollIntoView({behavior:'smooth',block:'nearest'});
    }
  });
}

/* ---------- Napi kvíz magyarázat ---------- */
var nk=$('.napi-kviz-box .quiz-kerdes');
if(nk){
  nk.addEventListener('change',function(){
    var v=parseInt(nk.getAttribute('data-v'),10);
    var val=$('input:checked',nk); if(!val)return;
    var jo=parseInt(val.value,10)===v;
    var er=$('.quiz-eredmeny',nk);
    er.textContent=(jo?'✓ Helyes! ':'✗ Nem egészen. ')+nk.getAttribute('data-magy');
    er.className='quiz-eredmeny '+(jo?'jo':'hibas');
  });
}

/* ---------- Eszköz-varázsló ---------- */
var vw=$('[data-varazslo]');
if(vw){
  var valasz={cel:null,szint:null,ar:null};
  var KATS={
    "Szövegeket írni és javítani":["Chat / általános","Irodai integráció"],
    "Kutatni és tájékozódni":["Kereső / kutatás","Tanulás / dokumentum"],
    "Képet/videót alkotni":["Képgenerálás","Videógenerálás","Zene / beszéd"],
    "Folyamatokat automatizálni":["Automatizálás"],
    "Tanulni, jegyzetelni":["Tanulás / dokumentum","Modellek / fejlesztő"]};
  vw.addEventListener('click',function(e){
    var b=e.target.closest('.varazslo-opcio'); if(!b)return;
    var kulcs=b.getAttribute('data-vk');
    $$('[data-vk="'+kulcs+'"]',vw).forEach(function(x){x.setAttribute('aria-pressed','false')});
    b.setAttribute('aria-pressed','true');
    valasz[kulcs]=b.getAttribute('data-vj');
    if(valasz.cel&&valasz.szint&&valasz.ar){
      fetch('/assets/tools-'+NYELV+'.json').then(function(r){return r.json()}).then(function(toolok){
        var tali=toolok.filter(function(t){
          var katJo=KATS[valasz.cel].some(function(k){return t.kat.indexOf(k.split(' /')[0])>-1||t.kat===k});
          var arJo=valasz.ar==="Először ingyenes"?/Ingyenes|próba|kiinduló|modellek/i.test(t.ar):true;
          return katJo&&arJo;
        }).slice(0,3);
        var ered=$('.varazslo-eredmeny',vw);
        ered.innerHTML=tali.length?
          '<div class="kartya-racs">'+tali.map(function(t){
            return '<a class="card tool-card" href="'+t.link+'" target="_blank" rel="noopener sponsored">'
              +'<span class="card-katsor"><span class="badge badge-kat">'+t.kat+'</span><span class="badge">'+t.ar+'</span></span>'
              +'<h3 class="card-cim">'+t.nev+'</h3><p class="card-leiras">'+t.mit+'</p>'
              +'<span class="card-nyil">Az eszköz megnyitása →</span></a>';
          }).join('')+'</div>'
          :'<p class="kicsi">Erre a kombinációra most nincs pontos találat — nézd meg a teljes eszköztárat.</p>';
      });
    }
  });
}

/* ---------- Felolvasás (hu-HU) ---------- */
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-felolvas]'); if(!b)return;
  var szin=b.classList.toggle('aktiv');
  if(!window.speechSynthesis){b.classList.remove('aktiv');return;}
  window.speechSynthesis.cancel();
  if(!szin)return;
  var szoveg=b.getAttribute('data-felolvas')+' '+(document.querySelector('.lecke-torzs')?document.querySelector('.lecke-torzs').textContent:'');
  var mondat=new SpeechSynthesisUtterance(szoveg.slice(0,3000));
  mondat.lang='hu-HU'; mondat.rate=1.02;
  var hu=window.speechSynthesis.getVoices().find(function(v){return v.lang&&v.lang.indexOf('hu')===0});
  if(hu)mondat.voice=hu;
  window.speechSynthesis.speak(mondat);
});

/* ---------- Megosztás ---------- */
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-megosztas]'); if(!b)return;
  var url=location.href;
  if(navigator.share){navigator.share({title:document.title,url:url}).catch(function(){});}
  else if(navigator.clipboard){navigator.clipboard.writeText(url).then(function(){
    var regi=b.textContent;b.textContent='Link a vágólapon ✓';b.classList.add('aktiv');
    setTimeout(function(){b.textContent=regi;b.classList.remove('aktiv')},1800);
  });}
});

/* ---------- Olvasnivaló ---------- */
function olvasLista(){ return (jl('kt-olvasnavalo')||[]); }
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-olvasnavalo]'); if(!b)return;
  var id=b.getAttribute('data-olvasnavalo');
  var l=olvasLista(), i=l.indexOf(id);
  if(i>-1){l.splice(i,1);b.classList.remove('aktiv');}
  else{l.push(id);b.classList.add('aktiv');}
  kulr('kt-olvasnavalo',JSON.stringify(l));
  $$( '[data-olvasnavalo-szam]').forEach(function(s){s.textContent=l.length});
});
document.addEventListener('DOMContentLoaded',function(){
  $$('.kesz-gomb').forEach(function(g){
    var id=g.getAttribute('data-lesson');
    var b=document.createElement('button');
    b.className='eszkoz-gomb';b.type='button';b.setAttribute('data-olvasnavalo',id);
    b.textContent='Olvasnivalóra';
    g.parentNode.insertBefore(b,g.nextSibling);
    if(olvasLista().indexOf(id)>-1)b.classList.add('aktiv');
  });
  $$('[data-olvasnavalo-szam]').forEach(function(s){s.textContent=olvasLista().length});
  var doboz=$('[data-olvasnavalo-lista]');
  if(doboz){
    var l=olvasLista();
    if(!l.length)return;
    fetch('/assets/pages-map-'+NYELV+'.json').then(function(r){return r.json()}).then(function(mapa){
      doboz.innerHTML=l.filter(function(id){return mapa[id]}).map(function(id){
        var x=mapa[id];
        return '<a class="card lesson-card" href="'+x.u+'"><span class="badge badge-modul">'+x.m.toUpperCase()+'</span>'
          +'<h3 class="card-cim">'+x.t+'</h3><span class="card-nyil">Megnyitom →</span></a>';
      }).join('');
    });
  }
});

/* ---------- Reakciók ---------- */
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-reakcio]'); if(!b)return;
  var id=b.getAttribute('data-lesson'), v=b.getAttribute('data-reakcio');
  kulr('kt-reakcio-'+id,v);
  $$('[data-reakcio][data-lesson="'+id+'"]').forEach(function(x){x.classList.remove('aktiv')});
  b.classList.add('aktiv');
  var er=$('.reakcio-eredmeny');
  if(er)er.textContent=v==='igen'?'Köszönjük! Jegyzünk magunknak.':'Köszönjük — ebben a modulban javítunk.';
});

/* ---------- Hír-kategória szűrő ---------- */
var katSor=$('.kat-sor');
if(katSor){
  katSor.addEventListener('click',function(e){
    var b=e.target.closest('.kat-cimke'); if(!b)return;
    var aktiv=b.classList.contains('aktiv');
    $$('.kat-cimke').forEach(function(x){x.classList.remove('aktiv')});
    if(aktiv){ $$('.news-item').forEach(function(n){n.classList.remove('rejtett')}); return; }
    b.classList.add('aktiv');
    var kat=b.getAttribute('data-katszuro');
    $$('.news-item').forEach(function(n){
      n.classList.toggle('rejtett',n.getAttribute('data-kat')!==kat);
    });
  });
}
})();

/* ================= KiMitTud VIZSGA MOTOR ================= */
(function(){
"use strict";
var NYELV=document.documentElement.getAttribute('lang')||'hu';
function kulf(m){try{return localStorage.getItem(m)}catch(e){return null}}
function kulr(m,v){try{localStorage.setItem(m,v)}catch(e){}}
function jl(m){try{return JSON.parse(kulf(m)||'null')}catch(e){return null}}

var urlap=document.querySelector('[data-vizsga]');
// FONTOS: ne lépjünk ki az egész blokkból, ha nincs vizsga — a fiók/badge kód ezután is fusson.
if(urlap){
var szint=urlap.getAttribute('data-vizsga');
var kuszob=parseInt(urlap.getAttribute('data-kuszob'),10)||70;
var kulcs=null;

fetch('/assets/vizsga-kulcs.json').then(function(r){return r.json()}).then(function(d){kulcs=d;})
  .catch(function(){
    // ha nincs kulcs, a vizsga nem értékelhető — jelezzük, ne hazudjunk
    var v=urlap.querySelector('.vizsga-vegeredmeny');
    v.hidden=false; v.className='vizsga-vegeredmeny hiba';
    v.textContent='Az értékelő most nem érhető el. Próbáld újratölteni az oldalt.';
    var g=urlap.querySelector('button[type=submit]'); if(g) g.disabled=true;
  });

urlap.addEventListener('submit',function(e){
  e.preventDefault();
  if(!kulcs) return;
  var kerdesek=urlap.querySelectorAll('[data-q]');
  var valaszott=urlap.querySelectorAll('input:checked').length;
  if(valaszott<kerdesek.length){
    var hianyzo=kerdesek.length-valaszott;
    var v=urlap.querySelector('.vizsga-vegeredmeny');
    v.hidden=false; v.className='vizsga-vegeredmeny hiba';
    v.textContent='Még '+hianyzo+' kérdésre nem válaszoltál. Görgess vissza, és egészítsd ki.';
    var elso=null;
    kerdesek.forEach(function(q){
      if(!q.querySelector('input:checked') && !elso) elso=q;
    });
    if(elso) elso.scrollIntoView({behavior:'smooth',block:'center'});
    return;
  }
  var jo=0, reszletek=[];
  kerdesek.forEach(function(q,i){
    var val=parseInt(q.querySelector('input:checked').value,10);
    var helyes=val===kulcs.valaszok[szint][i];
    if(helyes) jo++;
    reszletek.push({i:i,helyes:helyes,jo:kulcs.valaszok[szint][i],val:val});
    q.classList.toggle('jo',helyes);
    q.classList.toggle('hibas',!helyes);
  });
  var szazalek=Math.round(100*jo/kerdesek.length);
  var sikeres=szazalek>=kuszob;
  var v=urlap.querySelector('.vizsga-vegeredmeny');
  v.hidden=false;
  v.className='vizsga-vegeredmeny '+(sikeres?'sikeres':'bukott');
  var html='<h2>'+(sikeres?'Sikeres vizsga! 🎉':'Nem sikerült — de közel vagy.')+'</h2>'
    +'<p class="vizsga-eredmeny-szam">'+jo+' / '+kerdesek.length+' helyes · '+szazalek+'% <span class="kicsi">(küszöb: '+kuszob+'%)</span></p>';
  if(sikeres){
    var badge={szint:szint,nev:document.querySelector('.hero-cim').textContent.trim(),
               eredmeny:szazalek,datum:new Date().toISOString().slice(0,10)};
    var lista=jl('kt-badge-ek')||[];
    lista=lista.filter(function(b){return b.szint!==szint});
    lista.push(badge);
    kulr('kt-badge-ek',JSON.stringify(lista));
    html+='<p>A <strong>'+badge.nev+'</strong> badge felkerült a fiókodra.</p>'
      +'<p class="vizsga-akciok-u"><a class="btn btn-primary" href="/badges/#sajat">Badge megtekintése</a> '
      +'<button class="btn btn-ghost" type="button" data-tanusitvany="'+szint+'">Tanúsítvány letöltése</button></p>';
  } else {
    html+='<p>Nézd át a piros kérdéseket — mindegyik mellett ott a magyarázat. Egy újabb próbálkozás díjmentes.</p>'
      +'<p class="vizsga-akciok-u"><button class="btn btn-primary" type="button" data-ujra>Újra próbálom</button></p>';
  }
  v.innerHTML=html;
  v.scrollIntoView({behavior:'smooth',block:'center'});

  // magyarázatok
  reszletek.forEach(function(r){
    var q=urlap.querySelector('[data-q="'+r.i+'"]');
    var mag=document.createElement('p');
    mag.className='vizsga-magyar'+(r.helyes?' jo':'');
    mag.innerHTML=(r.helyes?'✓ ':'✗ Helyes: <strong>'
      +q.querySelectorAll('.vizsga-opcio span')[r.jo].textContent+'</strong> — ')
      +kulcs.magyarazat[szint][r.i];
    q.appendChild(mag);
  });
});

}  // if(urlap) vége — a vizsga-specifikus kód idáig tart

document.addEventListener('click',function(e){
  if(e.target.closest('[data-ujra]')){ location.reload(); }
  var t=e.target.closest('[data-tanusitvany]');
  if(t){ tanusitvany(t.getAttribute('data-tanusitvany')); }
});

function tanusitvany(szint){
  var lista=jl('kt-badge-ek')||[];
  var b=lista.filter(function(x){return x.szint===szint})[0];
  if(!b) return;
  var nev=(jl('kt-fiok')||{}).nev || 'Kimit tud? tanuló';
  var canvas=document.createElement('canvas');
  canvas.width=1400; canvas.height=990;
  var c=canvas.getContext('2d');
  c.fillStyle='#F6F8FC'; c.fillRect(0,0,1400,990);
  c.fillStyle='#16305B'; c.fillRect(0,0,1400,26); c.fillRect(0,964,1400,26);
  c.strokeStyle='#8A6A12'; c.lineWidth=3; c.strokeRect(46,46,1308,898);
  c.fillStyle='#8A6A12'; c.font='600 22px Montserrat, sans-serif'; c.textAlign='center';
  c.fillText('KIMIT TUD? · MI-MINI-MBA',700,140);
  c.fillStyle='#16233B'; c.font='700 64px Cormorant, Georgia, serif';
  c.fillText('TANÚSÍTVÁNY',700,240);
  c.fillStyle='#44506B'; c.font='400 24px Montserrat, sans-serif';
  c.fillText('ezzel igazolja, hogy',700,320);
  c.fillStyle='#16305B'; c.font='700 54px Cormorant, Georgia, serif';
  c.fillText(nev,700,410);
  c.fillStyle='#44506B'; c.font='400 26px Montserrat, sans-serif';
  c.fillText('sikeresen teljesítette a',700,480);
  c.fillStyle='#8A6A12'; c.font='700 44px Cormorant, Georgia, serif';
  c.fillText(b.nev,700,550);
  c.fillStyle='#16233B'; c.font='600 30px Montserrat, sans-serif';
  c.fillText('vizsgát '+b.eredmeny+'%-os eredménnyel',700,620);
  c.fillStyle='#44506B'; c.font='400 22px Montserrat, sans-serif';
  c.fillText('Küszöb: '+kuszob+'% · Kiállítva: '+b.datum,700,700);
  c.fillText('Ellenőrzés: kimittud.com/badges',700,740);
  c.fillStyle='#8A6A12'; c.font='400 18px Montserrat, sans-serif';
  c.fillText('A tanúsítvány a Kimit tud? tananyagára épülő vizsga teljesítését igazolja, nem helyettesít diplomát.',700,860);
  var a=document.createElement('a');
  a.download='KiMitTud-'+szint+'-tanusitvany.png';
  a.href=canvas.toDataURL('image/png');
  a.click();
}

/* ---- Badge állapot a /badges/ oldalon + fiók ---- */
var badgeKartyak=document.querySelectorAll('[data-badge]');
if(badgeKartyak.length){
  var lista=jl('kt-badge-ek')||[];
  badgeKartyak.forEach(function(k){
    var id=k.getAttribute('data-badge');
    var b=lista.filter(function(x){return x.szint===id})[0];
    if(b){
      k.textContent='✓ Megszerezve · '+b.eredmeny+'% · '+b.datum;
      k.classList.add('megvan');
    } else {
      k.textContent='Még nincs meg — indulhat a vizsga.';
    }
  });
}
var sajat=document.querySelector('#sajat');
if(sajat){
  var lista2=jl('kt-badge-ek')||[];
  var doboz=document.querySelector('[data-sajat-badge-ek]');
  if(doboz){
    doboz.innerHTML=lista2.length?lista2.map(function(b){
      return '<div class="card badge-kartya badge-'+b.szint+'"><span class="badge-ikon">'
        +'<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="currentColor" stroke-width="1.6">'
        +'<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-2.5L17 22l-1.5-8"/></svg></span>'
        +'<h3 class="card-cim">'+b.nev+'</h3><p class="badge-szint-jel">'+b.eredmeny+'% · '+b.datum+'</p>'
        +'<button class="btn btn-ghost btn-sm" type="button" data-tanusitvany="'+b.szint+'">Tanúsítvány letöltése</button></div>';
    }).join(''):'<p class="kicsi">Még nincs badge-ed. <a href="/badges/">Vizsgázz most →</a></p>';
  }
}

/* ---- Fiók regisztráció (kliensoldali, helyi tárolással — szerver nélkül) ---- */
var fiokUrlap=document.querySelector('[data-fiok="regisztracio"]');
if(fiokUrlap){
  var meglevo=jl('kt-fiok');
  if(meglevo){
    var profil=document.querySelector('[data-fiok-profil]');
    if(profil){ profil.hidden=false;
      document.querySelector('[data-fiok-nev]').textContent='Név: '+meglevo.nev;
      var bk=(jl('kt-badge-ek')||[]).map(function(b){return b.nev}).join(', ')||'még nincs';
      document.querySelector('[data-fiok-badge-ek]').textContent='Badge-ek: '+bk;
    }
    fiokUrlap.querySelector('h2').textContent='Új fiók létrehozása (már van egy ezen az eszközön: '+meglevo.nev+')';
  }
  fiokUrlap.addEventListener('submit',function(e){
    e.preventDefault();
    var nev=fiokUrlap.nev.value.trim(), email=fiokUrlap.email.value.trim(), jelszo=fiokUrlap.jelszo.value;
    var hiba=fiokUrlap.querySelector('.mezo-hiba');
    function baj(uzenet){hiba.hidden=false;hiba.textContent=uzenet;return false;}
    if(nev.length<2) return baj('Add meg a neved (legalább 2 karakter).');
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return baj('Az e-mail-cím formátuma nem megfelelő.');
    if(jelszo.length<8) return baj('A jelszó legalább 8 karakter legyen.');
    hiba.hidden=true;
    kulr('kt-fiok',JSON.stringify({nev:nev,email:email,kor:fiokUrlap.kor.value,datum:new Date().toISOString().slice(0,10)}));
    var v=document.createElement('p');
    v.className='fiok-siker'; v.textContent='Fiók létrehozva — üdv, '+nev+'! A haladásod és a badge-eid mostantól ehhez a fiókhoz kötődnek ezen az eszközön.';
    fiokUrlap.appendChild(v);
    fiokUrlap.querySelector('button[type=submit]').disabled=true;
  });
}
})();
