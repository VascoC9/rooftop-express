  /* ---------- entrar com Google ou Apple, dentro da app ---------- */
  const W_=/*W*/,w=i=>(W_[M.lang]||W_.en)[i],BACK='rooftopexpress://login',nat=(m,o={})=>self.Capacitor.nativePromise('Entrar',m,o);let ways=null;
  const gone=e=>e?.code==='cancel';
  /* depois de entrar: traz o jogador e junta o progresso */
  async function landed(old){const u=me(),i=await rpc('me'),was=u.nick;if(old&&old.r!==M.ses.r)web('/rest/v1/rpc/delete_me',{},old.a).catch(()=>{});
    u.nick=i?.nick||'';u.cc=i?.cc||u.cc;u.code=i?.code;await sync();if(i)for(const m of['tour','may'])if(M.rec[m])(M.out??={})[m]??={p:M.rec[m],s:0,o:1};keep();for(const k in memo)delete memo[k];home();if(!i){edit();$('ni').value=was}else{shut();bell(784)}}
  async function enter(how,join){const k=await token(),link=!!(join&&k),old=!link&&k&&!M.goo?M.ses:null;try{const c=await nat('chave');
      if(how==='apple'){const a=await nat('apple',{nonce:c.hex});hold(await web('/auth/v1/token?grant_type=id_token',{provider:'apple',id_token:a.token,nonce:c.segredo,...(link?{link_identity:true}:{})},link?k:null))}
      else{const q=`provider=google&redirect_to=${encodeURIComponent(BACK)}&code_challenge=${c.resumo}&code_challenge_method=s256`,url=link?(await web('/auth/v1/user/identities/authorize?'+q+'&skip_http_redirect=true',null,k)).url:NET+'/auth/v1/authorize?'+q;
        const u=new URL((await nat('janela',{url})).url),g=x=>u.searchParams.get(x)||new URLSearchParams(u.hash.slice(1)).get(x);if(!g('code'))throw{code:g('error_code')||'erro',status:400};hold(await web('/auth/v1/token?grant_type=pkce',{auth_code:g('code'),code_verifier:c.segredo}))}
    }catch(e){if(gone(e))return;if(e?.code==='identity_already_exists'){edit('has:'+how);return}if(e?.status||e?.code){edit('gerr');return}throw e}
    await landed(old)}
  async function back(){if(NET&&M.goo)sync().then(()=>S.mode==='start'&&home()).catch(()=>{})}
  function doors(why){const u=me(),z=$('gz');if(M.goo){z.innerHTML=`<p class="gk">✓ ${w(0)}</p><button class="alt" id="no">${t('gout')}</button>`;$('no').onclick=()=>busy($('no'),async()=>{await sync().catch(()=>{});delete M.ses;delete M.goo;delete M.out;M.pl={nick:'',cc:u.cc,fr:0};for(const k in memo)delete memo[k];keep();shut()});return}
    (async()=>{ways??=(await web('/auth/v1/settings'))?.external;if(ways&&self.Capacitor.getPlatform?.()==='android')ways.apple=false;const has=String(why||'').startsWith('has:')?why.slice(4):'';if(!z.isConnected||!(ways?.google||ways?.apple))return;
      const b=(k,c,x)=>ways[k]&&(!has||has===k)?`<button class="go ${c}" data-w="${k}">${has?t('gsw'):x}</button>`:'';
      z.innerHTML=`<p class="gk">${has?w(1):t('googp')}</p>${b('apple','k','\uF8FF '+w(2))}${b('google','w',t('goog'))}`;for(const q of z.querySelectorAll('button'))q.onclick=()=>busy(q,()=>enter(q.dataset.w,!has&&!!u.nick))})().catch(()=>{})}
