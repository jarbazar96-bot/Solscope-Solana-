import os
import json
import cloudscraper
from flask import Flask, request, Response, send_file
from urllib.parse import unquote, urlsplit
import re

app = Flask(__name__)

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

HEADERS = {
    'Referer':         'https://gmgn.ai/',
    'Accept':          'application/json',
    'Accept-Language': 'en-US,en;q=0.9',
}

@app.route('/')
def index():
    return send_file(os.path.join(app.root_path, 'wallet-tracker.html'), max_age=0)

def allowed_target(target):
    try:
        u = urlsplit(target)
        return u.scheme == 'https' and u.netloc == 'gmgn.ai' and (u.path.startswith('/defi/quotation/v1/') or re.fullmatch(r'/api/v1/wallet_stat/sol/[1-9A-HJ-NP-Za-km-z]{32,44}/7d', u.path) or re.fullmatch(r'/pf/api/v1/wallet/sol/[1-9A-HJ-NP-Za-km-z]{32,44}/profit_stat/7d', u.path)) and not u.fragment
    except ValueError:
        return False

@app.route('/proxy')
def proxy():
    target = unquote(request.query_string.decode('utf-8'))
    if not allowed_target(target):
        return {'error': 'invalid target'}, 400
    try:
        r = scraper.get(target, timeout=15, headers=HEADERS, allow_redirects=False)
        return Response(
            r.content, status=r.status_code,
            content_type=r.headers.get('Content-Type', 'application/json'),
            headers={'Access-Control-Allow-Origin': '*'}
        )
    except Exception as e:
        return Response(
            json.dumps({'error': str(e)}), status=502,
            content_type='application/json',
            headers={'Access-Control-Allow-Origin': '*'}
        )

# Debug endpoint: hit multiple known wallet stat URLs and return all raw responses
# Usage: /debug?addr=8y83ZUQH8gsbYa9qEyYF6Wdqw3so7L9ThsWREuCVXWTr
@app.route('/debug')
def debug():
    addr = request.args.get('addr', '')
    if not re.fullmatch(r'[1-9A-HJ-NP-Za-km-z]{32,44}', addr):
        return {'error': 'pass ?addr=WALLET_ADDRESS'}, 400

    endpoints = {
        'walletNew_7d':  f'https://gmgn.ai/defi/quotation/v1/smartmoney/sol/walletNew/{addr}?period=7d',
        'walletNew_30d': f'https://gmgn.ai/defi/quotation/v1/smartmoney/sol/walletNew/{addr}?period=30d',
        'wallet_stat_7d':  f'https://gmgn.ai/defi/quotation/v1/wallet_stat/sol/{addr}?period=7d',
        'wallet_stat_30d': f'https://gmgn.ai/defi/quotation/v1/wallet_stat/sol/{addr}?period=30d',
        'analysis_30d':  f'https://gmgn.ai/api/v1/wallet_analysis/sol/{addr}?period=30d',
        'analysis_7d':   f'https://gmgn.ai/api/v1/wallet_analysis/sol/{addr}?period=7d',
        'activity':      f'https://gmgn.ai/defi/quotation/v1/wallet_activity/sol/{addr}?limit=1',
    }

    results = {}
    for name, url in endpoints.items():
        try:
            r = scraper.get(url, timeout=10, headers=HEADERS, allow_redirects=False)
            try:
                results[name] = {'status': r.status_code, 'data': r.json()}
            except Exception:
                results[name] = {'status': r.status_code, 'raw': r.text[:500]}
        except Exception as e:
            results[name] = {'error': str(e)}

    return Response(
        json.dumps(results, indent=2),
        content_type='application/json',
        headers={'Access-Control-Allow-Origin': '*'}
    )

# V36 creator gate. Positive and zero responses are validated separately.
def parse_creator(addr, payload):
    if not isinstance(payload,dict) or payload.get('code') != 0:
        return {'dev_status':'unknown','dev_reason':'GMGN unsuccessful response'}
    d=payload.get('data')
    if not isinstance(d,dict): return {'dev_status':'unknown','dev_reason':'Missing data'}
    try:
        counts=[d[k] for k in ('inner_count','open_count')]
        if any(type(x) is not int or x<0 for x in counts): raise ValueError()
        total=sum(counts)
        info=d.get('creator_ath_info') or {}
        creator=info.get('creator')
        tokens=d.get('tokens')
        if creator and creator!=addr: raise ValueError()
        if total>0 and creator!=addr: raise ValueError()
        if total==0 and (tokens!=[] or d.get('last_create_timestamp') not in (0,None) or creator): raise ValueError()
        return {'dev_status':'rejected' if total else 'clear','dev_count':total,'dev_checked_at':time.time()}
    except (ValueError,TypeError,KeyError,AttributeError):
        return {'dev_status':'unknown','dev_reason':'Unverified or inconsistent creator response'}

def check_creator(addr):
    from email.utils import parsedate_to_datetime
    with _creator_lock:
        with analysis_db() as db:
            row=db.execute('SELECT at,result FROM creator_checks WHERE addr=?',(addr,)).fetchone()
            gate=db.execute('SELECT until FROM creator_gate WHERE id=1').fetchone()
        now=time.time()
        if row and now-row[0]<86400:
            cached=json.loads(row[1])
            if cached.get('dev_status') in ('clear','rejected'): return cached
        if gate and gate[0]>now:
            return {'dev_status':'unknown','dev_reason':'GMGN cooldown','retry_after':math.ceil(gate[0]-now),'dev_paused':True}
        try:
            r=scraper.get(f'https://gmgn.ai/api/v1/dev_created_tokens/sol/{addr}',timeout=15,headers=HEADERS,allow_redirects=False)
            if r.status_code==429:
                raw=r.headers.get('Retry-After','')
                try: delay=float(raw)
                except ValueError:
                    try: delay=parsedate_to_datetime(raw).timestamp()-time.time()
                    except Exception: delay=300
                delay=max(10,math.ceil(delay)) if math.isfinite(delay) else 300
                with analysis_db() as db: db.execute('INSERT OR REPLACE INTO creator_gate VALUES (1,?)',(time.time()+delay,))
                return {'dev_status':'unknown','dev_reason':'GMGN HTTP 429','retry_after':delay,'dev_paused':True}
            result=parse_creator(addr,r.json()) if r.status_code==200 else {'dev_status':'unknown','dev_reason':f'GMGN HTTP {r.status_code}'}
        except Exception as exc:
            result={'dev_status':'unknown','dev_reason':type(exc).__name__}
        with analysis_db() as db:
            db.execute('INSERT OR REPLACE INTO creator_gate VALUES (1,?)',(time.time()+10,))
            if result['dev_status']!='unknown': db.execute('INSERT OR REPLACE INTO creator_checks VALUES (?,?,?)',(addr,time.time(),json.dumps(result)))
        return result


@app.route('/api/dedge/top-wallets')
def dedge_top_wallets():
    import requests
    try:
        r=requests.get('https://api.dedge.pro/public/top-wallets',headers={'Accept':'application/json'},timeout=25,allow_redirects=False)
        if r.status_code!=200:
            return {'error':f'dEdge HTTP {r.status_code}'},502
        payload=r.json()
        def locate(obj,depth=0):
            if depth>5:return None
            if isinstance(obj,list):
                return obj if obj and all(isinstance(x,dict) and 'wallet_address' in x for x in obj) else None
            if isinstance(obj,dict):
                for key in ('wallets','data','results','items','top_wallets'):
                    if key in obj:
                        found=locate(obj[key],depth+1)
                        if found is not None:return found
            return None
        rows=locate(payload)
        if rows is None:return {'error':'Unrecognized or empty dEdge response'},502
        keys=('wallet_address','win_rate_percent','realized_sol_7d','hold_p50_s','hold_p75_s','trades_closed','tokens_traded','last_trade_age_hours','followable','verdict')
        return {'wallets':[{k:w.get(k) for k in keys} for w in rows if isinstance(w.get('wallet_address'),str) and re.fullmatch(r'[1-9A-HJ-NP-Za-km-z]{32,44}',w['wallet_address'])],'helius_requests':0}
    except Exception as exc:
        return {'error':f'dEdge request failed: {type(exc).__name__}'},502

@app.route('/debug/dev')
def debug_dev():
    addr=request.args.get('addr','')
    if not re.fullmatch(r'[1-9A-HJ-NP-Za-km-z]{32,44}',addr): return {'error':'Invalid wallet'},400
    return {'version':'V36','wallet':addr,'helius_requests':0,**check_creator(addr)}

@app.route('/proxy', methods=['OPTIONS'])
def proxy_options():
    return Response('', headers={
        'Access-Control-Allow-Origin':  '*',
        'Access-Control-Allow-Methods': 'GET, OPTIONS',
        'Access-Control-Allow-Headers': '*',
    })

# Helius connectivity test: never expose the RPC URL or API key.
import requests
import time
import sqlite3
import shutil
from datetime import datetime, timezone
import math
from threading import Lock

_health_lock = Lock()
_health_cache = {"at": 0, "result": None}

@app.route('/api/helius/status')
def helius_status():
    url = os.environ.get('HELIUS_RPC_URL', '').strip()
    if not url:
        return {'configured': False, 'connected': False}, 503
    with _health_lock:
        if time.monotonic() - _health_cache['at'] < 60 and _health_cache['result'] is not None:
            result = _health_cache['result']
        else:
            try:
                r = requests.post(url, json={'jsonrpc':'2.0','id':1,'method':'getHealth'}, timeout=10, allow_redirects=False)
                r.raise_for_status()
                connected = r.json().get('result') == 'ok'
            except (requests.RequestException, ValueError):
                connected = False
            result = {'configured': True, 'connected': connected}
            _health_cache.update(at=time.monotonic(), result=result)
    return result, 200 if result['connected'] else 503

from urllib.parse import parse_qs
from collections import defaultdict, deque
from decimal import Decimal
from statistics import median

_analysis_lock = Lock()
_creator_lock = Lock()
_analysis_cache = {}
_analysis_calls = deque()
CACHE_TTL = 7 * 86400
DB_PATH = os.environ.get('HELIUS_CACHE_DB', '/data/helius.sqlite3' if os.path.isdir('/data') else 'helius.sqlite3')
def analysis_db():
    db = sqlite3.connect(DB_PATH, timeout=10)
    db.execute('CREATE TABLE IF NOT EXISTS analyses (addr TEXT PRIMARY KEY, at REAL, result TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS raw_samples (addr TEXT PRIMARY KEY, at REAL, txs TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS usage (at REAL, endpoint TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS checkpoints (addr TEXT PRIMARY KEY, at REAL, pages INTEGER, cursor TEXT, txs TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS creator_checks (addr TEXT PRIMARY KEY, at REAL, result TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS creator_gate (id INTEGER PRIMARY KEY, until REAL)')
    return db


@app.route('/api/helius/stored-addresses')
def stored_addresses():
    with analysis_db() as db:
        rows=db.execute('SELECT addr FROM raw_samples').fetchall()
    return {'addresses':[r[0] for r in rows], 'helius_requests':0}

@app.route('/api/helius/usage')
def helius_usage():
    with analysis_db() as db:
        total=db.execute('SELECT COUNT(*) FROM usage').fetchone()[0]
        recent=db.execute('SELECT COUNT(*) FROM usage WHERE at>?',(time.time()-86400,)).fetchone()[0]
    return {'analysis_requests_total':total,'analysis_requests_24h':recent,'credits_verified':False}


@app.route('/api/helius/analyze')
def helius_analyze():
    addr = request.args.get('addr', '')
    if not re.fullmatch(r'[1-9A-HJ-NP-Za-km-z]{32,44}', addr):
        return {'error':'Invalid wallet'}, 400
    key = parse_qs(urlsplit(os.environ.get('HELIUS_RPC_URL','')).query).get('api-key',[''])[0]
    with _analysis_lock:
        now = time.time()
        offline=request.args.get('offline')=='1'
        if offline:
            with analysis_db() as db:
                row=db.execute('SELECT at,result FROM creator_checks WHERE addr=?',(addr,)).fetchone()
            dev=json.loads(row[1]) if row and now-row[0]<86400 else {'dev_status':'unknown','dev_reason':'Offline: no fresh creator check'}
        else:
            dev=check_creator(addr)
            if dev['dev_status']!='clear':
                return {'version':28,'analyzed_at':now,'early_rejected':False,**dev}
        with analysis_db() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT at,result FROM analyses WHERE addr=?', (addr,)).fetchone()
            if row and not offline and now-row[0]<CACHE_TTL and json.loads(row[1]).get('version')==28 and 'profit_quote_samples' in json.loads(row[1]):
                cached=json.loads(row[1]); cached['analyzed_at']=row[0]; return {**cached,**dev}
        try:
            txs=[]; seen=set(); before=None; start=0
            with analysis_db() as db:
                raw=db.execute('SELECT at,txs FROM raw_samples WHERE addr=?',(addr,)).fetchone()
            if raw and (now-raw[0]<CACHE_TTL or request.args.get('offline')=='1'):
                txs=json.loads(raw[1]); result=analyze_sample(addr,txs)
                result['early_rejected']=reject_fast(result)
                if result['early_rejected']: result['analysis_status']='early_rejected'
                result['analyzed_at']=raw[0]
                result['history_pages']=(len(txs)+99)//100
                result['reused_raw_sample']=True
                with analysis_db() as db:
                    db.execute('INSERT OR REPLACE INTO analyses VALUES (?,?,?)',(addr,raw[0],json.dumps(result)))
                return {**result,**dev}
            if request.args.get('offline')=='1':
                return {'error':'No stored raw sample; offline mode'}, 404
            if not key:
                return {'error':'Helius API key not configured; no fresh cached sample'}, 503
            with analysis_db() as db:
                checkpoint=db.execute('SELECT at,pages,cursor,txs FROM checkpoints WHERE addr=?',(addr,)).fetchone()
            if checkpoint and now-checkpoint[0]<86400:
                start=checkpoint[1]; before=checkpoint[2]; txs=json.loads(checkpoint[3]); seen={t.get('signature') for t in txs}
            for page in range(start, min(50,start+5) if request.args.get("auto_n")=="1" else 50):
                params={'api-key':key,'limit':100}
                if before: params['before']=before
                with analysis_db() as db:
                    db.execute('BEGIN IMMEDIATE')
                    try: cap=int(os.environ.get('SOLScope_HELIUS_DAILY_REQUESTS','0'))
                    except ValueError: cap=0
                    used=db.execute('SELECT COUNT(*) FROM usage WHERE at>?',(time.time()-86400,)).fetchone()[0]
                    if request.args.get('auto_n')=='1':
                        try: cost=int(os.environ.get('SOLSCOPE_HELIUS_CREDIT_UPPER_BOUND','0'))
                        except ValueError: cost=0
                        if cost<=0 or cap*cost>10000: return {'error':'Automatic credit budget unverified'},429
                    if cap<=0 or used>=cap:
                        return {'error':'V64: daily enhanced request budget reached or not configured','saved_pages':page},429
                    if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free < 64*1024*1024:
                        return {'error':'V64: storage safety threshold (64 MiB free)','saved_pages':page},507
                    db.execute('INSERT INTO usage VALUES (?,?)',(time.time(),'enhanced_transactions'))
                r=requests.get(f'https://api.helius.xyz/v0/addresses/{addr}/transactions', params=params,timeout=(5,20),allow_redirects=False)
                if r.status_code == 429:
                    retry=r.headers.get('Retry-After','60')
                    try: retry=max(1,int(retry))
                    except ValueError: retry=60
                    return {'error':'Helius HTTP 429: rate limit','retry_after':retry,'saved_pages':page},429
                if r.status_code != 200: return {'error':f'Helius HTTP {r.status_code}', 'saved_pages':page},502
                batch=r.json()
                if not isinstance(batch,list): raise ValueError()
                for t in batch:
                    sig=t.get('signature')
                    if sig and sig not in seen: seen.add(sig); txs.append(t)
                if len(batch)<100: break
                if True:
                    probe=analyze_sample(addr,txs)
                    # Older history can resolve missing inventory, but not unsupported swap decoding.
                    if reject_fast(probe):
                        break
                    if request.args.get("strict60")=="1" and strict_stop40(probe):
                        break
                    if page >= 9 and probe['buy_legs']==0:
                        break
                    if page >= 4 and not probe['unmatched_sells'] and probe['profit_tokens'] >= 20:
                        break
                cursor=batch[-1].get('signature')
                if not cursor or cursor==before: break
                before=cursor
                if page<49 and request.args.get("auto_n")!="1":
                    with analysis_db() as db:
                        db.execute('INSERT OR REPLACE INTO checkpoints VALUES (?,?,?,?,?)',(addr,time.time(),page+1,before,json.dumps(txs)))
                time.sleep(0.35)
            result=analyze_sample(addr,txs)
            result["history_pages"]=page+1
            if request.args.get("strict60")=="1" and strict_stop40(result):
                result["strict_stop40"]=True
            if page>=9 and result["buy_legs"]==0:
                result["sample_stop_reason"]="No detected buys after at least 1000 requested transactions"
            result["early_rejected"]=reject_fast(result)
            if result["early_rejected"]: result["analysis_status"]="early_rejected"
            # Creator tracing deferred while validating holding time.
        except requests.Timeout:
            return {'error':'Helius request timeout', 'saved_pages':locals().get('page',0)},502
        except requests.RequestException:
            return {'error':'Helius connection failure', 'saved_pages':locals().get('page',0)},502
        except (ValueError, TypeError, KeyError, ArithmeticError, AttributeError) as exc:
            return {'error':'Helius data processing: '+type(exc).__name__, 'saved_pages':locals().get('page',0)},502
        result['analyzed_at']=time.time()
        if request.args.get('auto_n')=='1': return {**result,**dev}
        with analysis_db() as db:
            db.execute('INSERT OR REPLACE INTO analyses VALUES (?,?,?)',(addr,result['analyzed_at'],json.dumps(result)))
            db.execute('INSERT OR REPLACE INTO raw_samples VALUES (?,?,?)',(addr,result['analyzed_at'],json.dumps(txs)))
            db.execute('DELETE FROM raw_samples WHERE at<?',(time.time()-CACHE_TTL,))
            db.execute('DELETE FROM checkpoints WHERE addr=?',(addr,))
        return {**result,**dev}

def strict_stop40(result):
    return bool(result.get("verified_fast40")) or strict_stop39(result)

def strict_stop39(result):
    age=result.get("min_full_match_hold_seconds")
    return (age is not None and age<60 and result.get("matched_sells",0)>=1
            and result.get("inferred_swaps")==0 and result.get("unmatched_sells")==0
            and result.get("decoded_swaps")==result.get("swaps"))

def reject_fast(result):
    # Provisional policy: reject only with sufficient matched sales.
    return result.get("matched_sells",0)>=10 and (result.get("fast_sell_pct_60s") or 0)>=50

def analyze_sample(addr,txs):
    quote={'So11111111111111111111111111111111111111112','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v','Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'}
    lots=defaultdict(deque); holds=[]; mint_signals=0; receipt_legs=0; outgoing_legs=0; bought_mints=set(); swaps=0; buys=0; sells=0; unmatched=0; decoded=0
    origins=defaultdict(int); evidence=[]; partial=0; partial_holds=[]
    full_match_ages=[]; min_lot_ages=[]; receipt_holds=[]; inferred=0; weighted_holds=[]; receipt_sales=0
    first_buy={}; first_sell={}; matched_mints=set(); early_mints=set(); verified_fast=[]
    valid=[t for t in txs if isinstance(t,dict) and isinstance(t.get('timestamp'),(int,float)) and not t.get('transactionError')]
    for t in sorted(reversed(valid),key=lambda t:t['timestamp']):
        ts=t['timestamp']; typ=t.get('type'); event=(t.get('events') or {}).get('swap') or {}
        is_swap=typ=='SWAP' or bool(event)
        if typ in ('TOKEN_MINT','CREATE_TOKEN','CREATE_MINT','INITIALIZE_MINT','MINT_TO') and t.get('feePayer')==addr:
            mint_signals+=1
            evidence.append({'signature':t.get('signature'),'type':typ,'reason':'fee_payer_on_mint_related_transaction'})
        balances=defaultdict(Decimal); transfers=defaultdict(Decimal); events=defaultdict(Decimal)
        for account in t.get('accountData') or []:
            for v in account.get('tokenBalanceChanges') or []:
                if v.get('userAccount')!=addr or not v.get('mint'): continue
                raw=v.get('rawTokenAmount') or {}
                balances[v['mint']]+=Decimal(raw['tokenAmount']).scaleb(-int(raw['decimals']))
        for v in t.get('tokenTransfers') or []:
            if not v.get('mint') or v.get('tokenAmount') is None: continue
            n=Decimal(str(v['tokenAmount']))
            if v.get('toUserAccount')==addr: transfers[v['mint']]+=n
            if v.get('fromUserAccount')==addr: transfers[v['mint']]-=n
        for field,sign in [('tokenInputs',-1),('tokenOutputs',1)]:
            for v in event.get(field) or []:
                if v.get('userAccount')!=addr or not v.get('mint'): continue
                raw=v.get('rawTokenAmount') or {}
                if 'tokenAmount' in raw: events[v['mint']]+=sign*Decimal(raw['tokenAmount']).scaleb(-int(raw['decimals']))
        changes=dict(events); changes.update({m:d for m,d in transfers.items() if d}); changes.update({m:d for m,d in balances.items() if d})
        native=Decimal(0)
        for v in t.get('nativeTransfers') or []:
            n=Decimal(str(v.get('amount') or 0)) / Decimal(10**9)
            if v.get('toUserAccount')==addr: native+=n
            if v.get('fromUserAccount')==addr: native-=n
        quote_legs=[d for m,d in changes.items() if m in quote and d] or ([native] if native else [])
        nonquote=[d for m,d in changes.items() if m not in quote and d]
        # Inference is heuristic: exclude mint operations and require one asset leg.
        if not is_swap and typ not in ('TOKEN_MINT','CREATE_TOKEN','CREATE_MINT','INITIALIZE_MINT','MINT_TO') and len(nonquote)==1 and quote_legs and all(nonquote[0]*d<0 for d in quote_legs) and any(abs(d)>=Decimal('0.001') for d in quote_legs):
            is_swap=True; inferred+=1
        if is_swap:
            swaps+=1
            if any(d for m,d in changes.items() if m not in quote): decoded+=1
        for mint,delta in changes.items():
            if mint in quote or not delta: continue
            q=lots[mint]
            # Local corroboration: explicit swap classification, one asset, opposite quote,
            # independently matching wallet balance and transfer. No heuristic-only legs.
            verified=(typ=='SWAP' or bool(event)) and len(nonquote)==1 and bool(quote_legs) and all(delta*d<0 for d in quote_legs) and balances.get(mint)==delta and transfers.get(mint)==delta
            if delta>0:
                if is_swap: buys+=1; bought_mints.add(mint); first_buy.setdefault(mint,ts)
                else: receipt_legs+=1
                origin='swap' if is_swap else ('mint_related' if typ in ('TOKEN_MINT','CREATE_TOKEN','CREATE_MINT','INITIALIZE_MINT','MINT_TO') else 'non_swap_receipt')
                q.append([delta,ts,origin,verified,t.get("signature")])
            else:
                if is_swap:
                    sells+=1
                    if mint in first_buy: first_sell.setdefault(mint,ts-first_buy[mint])
                else: outgoing_legs+=1
                remaining=-delta; matched=[]; verified_matches=[]; all_verified=True; unknown=False; sale_origins=set(); bought_qty=Decimal(0); bought_age=Decimal(0); received_qty=Decimal(0); received_age=Decimal(0)
                while remaining>0 and q:
                    lot=q[0]; n=min(remaining,lot[0]); remaining-=n; lot[0]-=n
                    sale_origins.add(lot[2]); all_verified=all_verified and lot[3]
                    if lot[3] and lot[2]=="swap": verified_matches.append((ts-lot[1],lot[4]))
                    if lot[2]=='swap':
                        matched.append(ts-lot[1]); bought_qty+=n; bought_age+=n*Decimal(str(ts-lot[1]))
                    else:
                        unknown=True; received_qty+=n; received_age+=n*Decimal(str(ts-lot[1]))
                    if not lot[0]: q.popleft()
                if is_swap:
                    if received_qty:
                        receipt_sales+=1; receipt_holds.append(float(received_age/received_qty))
                    if bought_qty:
                        weighted_holds.append(float(bought_age/bought_qty))
                        min_lot_ages.extend(matched)
                    if remaining==0 and matched and not unknown and verified and all_verified:
                        for age,sig in verified_matches:
                            if age<60 and sig and t.get('signature') and len(verified_fast)<20:
                                verified_fast.append({'mint':mint,'seconds':age,'buy':sig,'sell':t['signature']})
                    if remaining==0 and matched and not unknown: holds.append(float(bought_age/bought_qty)); full_match_ages.extend(matched); matched_mints.add(mint)
                    else:
                        unmatched+=1
                        if remaining>0: sale_origins.add('unobserved_inventory')
                        if matched:
                            partial+=1; partial_holds.append(float(bought_age/bought_qty))
                    for origin in sale_origins: origins[origin]+=1
    return {'version':28,'verified_fast40':verified_fast,'min_full_match_hold_seconds':min(full_match_ages,default=None),**profit_sample(addr,txs),'min_first_sell_seconds':min(first_sell.values(),default=None),'early_first_sell_pct':100*sum(v<60 for v in first_sell.values())/len(first_sell) if first_sell else None,'first_sell_tokens':len(first_sell),'matched_tokens':len(matched_mints),'receipt_sale_pct':100*receipt_sales/sells if sells else None,'transfer_leg_pct':100*(receipt_legs+outgoing_legs)/(buys+sells+receipt_legs+outgoing_legs) if buys+sells+receipt_legs+outgoing_legs else None,'sample_bought_tokens':len(bought_mints),'min_hold_seconds':min(min_lot_ages) if min_lot_ages else None,'match_coverage_pct':100*len(holds)/sells if sells else None,'holding_method':'FIFO quantity-weighted per sale; full purchase matches only','inferred_swaps':inferred,'creator_tracing_deferred':True,'receipt_matched_sells':receipt_sales,'median_receipt_to_sell_seconds':median(receipt_holds) if receipt_holds else None,'avg_receipt_to_sell_seconds':sum(receipt_holds)/len(receipt_holds) if receipt_holds else None,'fast_sell_pct_10s':100*sum(h<=10 for h in holds)/len(holds) if holds else None,'fast_sell_pct_30s':100*sum(h<=30 for h in holds)/len(holds) if holds else None,'fast_sell_pct_60s':100*sum(h<=60 for h in holds)/len(holds) if holds else None,'sale_origin_counts':dict(origins),'partial_matched_sells':partial,'partial_median_hold_seconds':median(partial_holds) if partial_holds else None,'creator_evidence':evidence[:20],'analysis_status':'insufficient_data' if not holds or unmatched or decoded<swaps else 'sample_only','creator_verified':False,'history_may_be_incomplete':True,'sample_transactions':len(txs),'swaps':swaps,'decoded_swaps':decoded,'buy_legs':buys,'sell_legs':sells,'unmatched_sells':unmatched,'matched_sells':len(holds),'median_hold_seconds':median(holds) if holds else None,'avg_hold_seconds':sum(holds)/len(holds) if holds else None,'fast_sells':sum(h<=10 for h in holds) if holds else None,'mint_signals':mint_signals,'creator_status':'suspected' if mint_signals else 'unknown','oldest_timestamp':min((t['timestamp'] for t in valid),default=None),'newest_timestamp':max((t['timestamp'] for t in valid),default=None)}

def profit_sample(addr, txs):
    result=profit_sample_quote(addr,txs)
    result['profit_quote_samples']={}
    for name,mint in [('USDC','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v'),('USDT','Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB')]:
        q=profit_sample_quote(addr,txs,mint)
        result['profit_quote_samples'][name]={'fallback_swaps':q['profit_fallback_swaps'],'status':q['profit_status'],'tokens':q['profit_tokens'],'pnl':q['profit_pnl_sol'],'win_rate':q['profit_win_rate'],'roi_pct':q['profit_roi_pct'],'coverage_pct':q['profit_coverage_pct'],'exclusions':q['profit_exclusion_reasons'],'mint_audit':q['profit_mint_audit'],'scope':'FIFO same-quote only; excludes SOL network fees; no conversion; diagnostic only'}
    return result

def profit_sample_quote(addr, txs, quote=None):
    # Conservative SOL-only FIFO accounting; exclude ambiguous mints entirely.
    sol='So11111111111111111111111111111111111111112'
    stable={'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v','Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'}
    lots=defaultdict(deque); totals=defaultdict(lambda:[Decimal(0),Decimal(0)])
    bad=set(); reasons=defaultdict(set); sold=set(); sale_count=defaultdict(int); ambiguous_swaps=0; fallback_swaps=0
    valid=[t for t in txs if isinstance(t,dict) and isinstance(t.get('timestamp'),(int,float)) and not t.get('transactionError')]
    for t in sorted(reversed(valid),key=lambda t:t['timestamp']):
        event=(t.get('events') or {}).get('swap') or {}; d=defaultdict(Decimal)
        for a in t.get('accountData') or []:
            for v in a.get('tokenBalanceChanges') or []:
                if v.get('userAccount')==addr and v.get('mint'):
                    r=v.get('rawTokenAmount') or {}; d[v['mint']]+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
        # Transfer fallback only for detecting unsupported inventory changes.
        tr=defaultdict(Decimal)
        for v in t.get('tokenTransfers') or []:
            if not v.get('mint') or v.get('tokenAmount') is None: continue
            n=Decimal(str(v['tokenAmount']))
            if v.get('toUserAccount')==addr: tr[v['mint']]+=n
            if v.get('fromUserAccount')==addr: tr[v['mint']]-=n
        for m,n in tr.items():
            if m not in d: d[m]=n
        assets={m:n for m,n in d.items() if n and m!=sol and m not in stable}
        if not assets:
            if t.get('type')=='SWAP' or event: ambiguous_swaps+=1
            continue
        for m,n in assets.items():
            if n<0 and (event or t.get('type')=='SWAP'): sold.add(m)
        # Require explicit swap event and exactly one non-quote asset.
        q=Decimal(0); legs=[]
        for field,sign in [('nativeInput',-1),('nativeOutput',1)]:
            v=event.get(field) or {}
            if quote is None and v.get('account')==addr and v.get('amount') is not None: legs.append(sign*Decimal(str(v['amount']))/Decimal(10**9))
        for field,sign in [('tokenInputs',-1),('tokenOutputs',1)]:
            for v in event.get(field) or []:
                if v.get('userAccount')==addr and v.get('mint')==(quote or sol):
                    r=v.get('rawTokenAmount') or {}; legs.append(sign*Decimal(r['tokenAmount']).scaleb(-int(r['decimals'])))
        if len(legs)==1: q=legs[0]
        if quote is not None and event and len(assets)==1 and t.get('source') in ('JUPITER','RAYDIUM') and d.get(quote) and d.get(quote)==tr.get(quote) and not d.get(sol) and not any((event.get(f) or {}).get('account')==addr and (event.get(f) or {}).get('amount') not in (None,0,'0') for f in ('nativeInput','nativeOutput')):
            q=d[quote]
        fallback=False
        # Diagnostic-only stablecoin fallback: both wallet balance and transfer legs agree.
        if quote is not None and t.get('type')=='SWAP' and t.get('source') in ('JUPITER','RAYDIUM') and len(assets)==1 and not d.get(sol) and not any(d.get(x) for x in stable if x!=quote):
            m0,n0=next(iter(assets.items()))
            actual=defaultdict(Decimal)
            for a in t.get('accountData') or []:
                for v in a.get('tokenBalanceChanges') or []:
                    if v.get('userAccount')==addr and v.get('mint') in (m0,quote):
                        r=v['rawTokenAmount']; actual[v['mint']]+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
            q0=actual[quote]
            native_event=any((event.get(f) or {}).get('account')==addr and (event.get(f) or {}).get('amount') not in (None,0,'0') for f in ('nativeInput','nativeOutput'))
            if not native_event and actual[m0]==n0==tr.get(m0) and q0 and q0==tr.get(quote) and q0*n0<0:
                q=q0; fallback=True; fallback_swaps+=1
        if quote is None and not event and t.get('type')=='SWAP' and len(assets)==1 and not any(d.get(x) for x in stable):
            m0,n0=next(iter(assets.items()))
            # Require independently reported wallet token balance change and matching transfer.
            balance_qty=sum((Decimal(v['rawTokenAmount']['tokenAmount']).scaleb(-int(v['rawTokenAmount']['decimals'])) for a in t.get('accountData') or [] for v in a.get('tokenBalanceChanges') or [] if v.get('userAccount')==addr and v.get('mint')==m0),Decimal(0))
            # Only unambiguous wrapped SOL transfers; native SOL may include rent/tips.
            q0=d.get(sol,Decimal(0))
            # Pump AMM wrapped account can close in the same transaction.
            if t.get('source')=='PUMP_AMM' and not q0:
                q0=tr.get(sol,Decimal(0))
            if balance_qty==n0==tr.get(m0) and q0 and q0==tr.get(sol) and q0*n0<0 and (t.get('source')=='PUMP_AMM' or not any(addr in (v.get('fromUserAccount'),v.get('toUserAccount')) for v in t.get('nativeTransfers') or [])):
                q=q0; fallback=True; fallback_swaps+=1
        if quote is None and not event and not fallback and t.get('type')=='SWAP' and len(assets)==1 and not d.get(sol) and not any(d.get(x) for x in stable):
            m0,n0=next(iter(assets.items()))
            balance_qty=sum((Decimal(v['rawTokenAmount']['tokenAmount']).scaleb(-int(v['rawTokenAmount']['decimals'])) for a in t.get('accountData') or [] for v in a.get('tokenBalanceChanges') or [] if v.get('userAccount')==addr and v.get('mint')==m0),Decimal(0))
            native_legs=[]
            for v in t.get('nativeTransfers') or []:
                if v.get('fromUserAccount')==addr and v.get('toUserAccount')!=addr: native_legs.append(-Decimal(str(v.get('amount') or 0)))
                elif v.get('toUserAccount')==addr and v.get('fromUserAccount')!=addr: native_legs.append(Decimal(str(v.get('amount') or 0)))
            native_changes=[Decimal(str(a['nativeBalanceChange'])) for a in t.get('accountData') or [] if a.get('account')==addr and a.get('nativeBalanceChange') is not None]
            fee0=Decimal(str(t.get('fee') or 0)) if t.get('feePayer')==addr else Decimal(0)
            if balance_qty==n0==tr.get(m0) and len(native_legs)==1 and len(native_changes)==1 and native_changes[0]==native_legs[0]-fee0 and native_legs[0]*n0<0:
                q=native_legs[0]/Decimal(10**9); fallback=True; fallback_swaps+=1
        if (not event and not fallback) or len(assets)!=1 or not q or (any(d.get(m) for m in stable) if quote is None else (d.get(sol) or any(d.get(m) for m in stable if m!=quote) or d.get(quote)!=q)):
            bad.update(assets)
            reason = ('missing_swap_event' if t.get('type')=='SWAP' else 'non_swap_inventory_change') if not event else 'multiple_assets' if len(assets)!=1 else 'missing_or_multiple_sol_legs' if not q else 'stablecoin_leg'
            for m in assets:
                reasons[reason].add(m)
                if t.get('type')=='TRANSFER' and not event: reasons['direct_inventory_transfer'].add(m)
            # Keep inventory chronology even when cost or proceeds are unknown.
            for m,n in assets.items():
                if n>0: lots[m].append([n,None])
                else:
                    remaining=-n
                    while remaining>0 and lots[m]:
                        lot=lots[m][0]; used=min(remaining,lot[0]); remaining-=used; lot[0]-=used
                        if not lot[0]: lots[m].popleft()
            continue
        m,n=next(iter(assets.items()))
        # Require matching explicit token leg, not merely a transfer in the same transaction.
        field='tokenOutputs' if n>0 else 'tokenInputs'; event_qty=Decimal(0)
        for v in event.get(field) or []:
            if v.get('userAccount')==addr and v.get('mint')==m:
                r=v.get('rawTokenAmount') or {}; event_qty+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
        if n*q>=0 or (not fallback and event_qty!=abs(n)): bad.add(m); reasons['token_leg_mismatch'].add(m); continue
        if t.get('feePayer')==addr and t.get('fee') is None: bad.add(m); reasons['missing_fee'].add(m); continue
        fee=Decimal(str(t.get('fee') or 0))/Decimal(10**9) if quote is None and t.get('feePayer')==addr else Decimal(0)
        if n>0: lots[m].append([n,(-q+fee)/n]); continue
        remaining=-n; cost=Decimal(0); unknown_cost=False
        while remaining>0 and lots[m]:
            lot=lots[m][0]; used=min(remaining,lot[0]); remaining-=used; lot[0]-=used; 
            if lot[1] is None: unknown_cost=True
            else: cost+=used*lot[1]
            if not lot[0]: lots[m].popleft()
        if remaining or unknown_cost or cost<=0: bad.add(m); reasons['missing_purchase_cost'].add(m); continue
        totals[m][0]+=cost; totals[m][1]+=q-fee; sale_count[m]+=1
    rows=[(c,r) for m,(c,r) in totals.items() if m not in bad and c>0]
    count=len(rows); cost=sum((c for c,r in rows),Decimal(0)); pnl=sum((r-c for c,r in rows),Decimal(0)); wins=sum(r>c for c,r in rows); losses=sum(r<c for c,r in rows)
    return {'profit_fallback_swaps':fallback_swaps,'profit_scope':'explicit SOL swaps or corroborated native/wrapped SOL swaps (estimated fallback); FIFO realized portions; network fee only; sample not lifetime', 'profit_status':'partial' if bad or ambiguous_swaps or fallback_swaps or len(sold)!=count else ('sample_only' if count else 'insufficient'), 'profit_tokens':count,'profit_exclusion_reasons':{k:len(v) for k,v in reasons.items()},'profit_mint_audit':[{'mint':m,'sold':m in sold,'reasons':sorted(k for k,v in reasons.items() if m in v),'matched_sales':sale_count[m]} for m in sorted(bad)],'profit_excluded_sold_tokens':len(bad & sold),'profit_excluded_tokens':len(bad),'profit_ambiguous_swaps':ambiguous_swaps,'profit_coverage_pct':100*count/len(sold) if sold else None,'profit_win_rate':100*wins/count if count else None,'profit_pnl_sol':float(pnl) if count else None,'profit_roi_pct':float(100*pnl/cost) if cost else None,'profit_winning_tokens':wins if count else None,'profit_loss_pct':100*losses/count if count else None,'profit_deep_loss_pct':100*sum(r<c/2 for c,r in rows)/count if count else None}

def trace_receipts(addr, txs, key):
    # Bound additional requests to two token histories per analysis.
    candidates = defaultdict(set)
    sold = set()
    for t in txs:
        if t.get('transactionError'): continue
        swap = t.get('type') == 'SWAP' or bool((t.get('events') or {}).get('swap'))
        for v in t.get('tokenTransfers') or []:
            mint = v.get('mint')
            if not mint or mint in ('So11111111111111111111111111111111111111112','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v','Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'): continue
            if swap and v.get('fromUserAccount') == addr: sold.add(mint)
            if not swap and v.get('toUserAccount') == addr:
                sender = v.get('fromUserAccount')
                if sender and sender != addr: candidates[mint].add(sender)
    candidates = {m: sorted(s) for m,s in candidates.items() if m in sold}
    evidence = []
    checked = 0
    errors = 0
    for mint, senders in list(candidates.items())[:2]:
        try:
            r = requests.get(f'https://api.helius.xyz/v0/addresses/{mint}/transactions', params={'api-key':key,'limit':100},timeout=3,allow_redirects=False)
            if r.status_code != 200: errors += 1; continue
            batch = r.json()
            if not isinstance(batch,list): errors += 1; continue
            checked += 1
            for t in batch:
                if t.get('transactionError') or t.get('type') not in ('CREATE_TOKEN','CREATE_MINT','INITIALIZE_MINT','TOKEN_MINT','MINT_TO'): continue
                payer = t.get('feePayer')
                if payer == addr or payer in senders:
                    evidence.append({'mint':mint,'fee_payer':payer,'signature':t.get('signature'),'type':t.get('type'),'relationship':'wallet' if payer==addr else 'receipt_sender','reason':'mint_related_fee_payer_not_verified_creator'})
        except (requests.RequestException, ValueError, TypeError, AttributeError): errors += 1
    return {'version':6,'receipt_sender_candidates':dict(list(candidates.items())[:20]),'receipt_candidate_mints':len(candidates),'mint_histories_checked':checked,'mint_history_errors':errors,'mint_history_evidence':evidence[:20],'mint_history_scope':'latest_100_per_mint_max_2_mints','creator_verified':False,'receipt_origin_status':'mint_related_link_suspected' if evidence else 'unknown'}


@app.route('/api/v64/storage')
def storage64():
    root=os.path.dirname(os.path.abspath(DB_PATH))
    disk=shutil.disk_usage(root)
    with analysis_db() as db:
        counts={t:db.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in ('analyses','raw_samples','checkpoints','creator_checks')}
    return {'persistent_mount':os.path.ismount('/data'),'free_bytes':disk.free,'total_bytes':disk.total,'database_bytes':sum(os.path.getsize(DB_PATH+x) for x in ('','-wal','-shm','-journal') if os.path.isfile(DB_PATH+x)),'counts':counts,'enhanced_daily_limit':os.environ.get('SOLScope_HELIUS_DAILY_REQUESTS','0'),'credits_verified':False}

# V64B: explicit, authenticated, compressed browser snapshot.
import hmac
import zlib

@app.route('/api/v64/snapshot', methods=['GET','POST'])
def snapshot64():
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.headers.get('X-Storage-Token',''),secret):
        return {'error':'Storage token required'},403
    if request.method=='POST':
        if request.content_length is None or request.content_length>20*1024*1024:
            return {'error':'Snapshot too large'},413
        obj=request.get_json(silent=True)
        if not isinstance(obj,dict) or not isinstance(obj.get('wallets'),list) or not isinstance(obj.get('trending'),list) or not isinstance(obj.get('filters'),dict):
            return {'error':'Invalid snapshot'},400
        blob=zlib.compress(json.dumps(obj,separators=(',',':'),ensure_ascii=False).encode(),6)
        if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free < 64*1024*1024+3*len(blob):
            return {'error':'Insufficient free space'},507
    with analysis_db() as db:
        db.execute('CREATE TABLE IF NOT EXISTS browser_snapshot (id INTEGER PRIMARY KEY, at REAL, payload BLOB)')
        if request.method=='GET':
            row=db.execute('SELECT at,payload FROM browser_snapshot WHERE id=1').fetchone()
            if not row:return {'error':'No snapshot yet'},404
            return {'at':row[0],'snapshot':json.loads(zlib.decompress(row[1]))}
        db.execute('BEGIN IMMEDIATE')
        row=db.execute('SELECT at FROM browser_snapshot WHERE id=1').fetchone()
        if row and obj.get('revision')!=row[0]:return {'error':'Existing snapshot differs; restore first'},409
        at=time.time()
        db.execute('INSERT OR REPLACE INTO browser_snapshot VALUES (1,?,?)',(at,blob))
        return {'at':at,'compressed_bytes':len(blob),'wallets':len(obj['wallets']),'trending':len(obj['trending'])}

# V64C: bounded discovery queue, separate from the existing snapshot.
import threading
import contextlib
import fcntl

def auto_db64():
    db=sqlite3.connect(DB_PATH,timeout=10)
    db.execute('CREATE TABLE IF NOT EXISTS auto64_state (id INTEGER PRIMARY KEY, enabled INTEGER, last REAL, report TEXT)')
    db.execute("INSERT OR IGNORE INTO auto64_state (id,enabled,last,report) VALUES (1,0,0,'Not started')")
    db.execute('CREATE TABLE IF NOT EXISTS auto64_queue (address TEXT PRIMARY KEY, source TEXT, seen REAL, payload TEXT)')
    cols={r[1] for r in db.execute('PRAGMA table_info(auto64_state)')}
    for name in ('cycles','added','duplicates','started'):
        if name not in cols:
            try: db.execute('ALTER TABLE auto64_state ADD COLUMN '+name+' INTEGER NOT NULL DEFAULT 0')
            except sqlite3.OperationalError as e:
                if 'duplicate column' not in str(e).lower(): raise
    db.execute('CREATE TABLE IF NOT EXISTS auto65_review (address TEXT PRIMARY KEY, checked REAL, status TEXT, reason TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS auto71_cross (address TEXT PRIMARY KEY, checked REAL, status TEXT, reason TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS auto71_metrics (address TEXT PRIMARY KEY, checked REAL, payload TEXT)')
    db.commit()
    return db

def auto_state64():
    with contextlib.closing(auto_db64()) as db:
        return db.execute('SELECT enabled,last,report FROM auto64_state WHERE id=1').fetchone()

def snapshot_seeds64(db):
    row=db.execute("SELECT payload FROM browser_snapshot WHERE id=1").fetchone() if db.execute("SELECT 1 FROM sqlite_master WHERE name='browser_snapshot'").fetchone() else None
    if not row: return []
    data=json.loads(zlib.decompress(row[0]))
    result=[]
    for w in data.get('wallets',[]):
        if not isinstance(w,dict): continue
        a=w.get('address'); periods=w.get('_periods') or {}; d=periods.get('7d') or {}; m=periods.get('30d') or {}
        try:
            if not isinstance(a,str) or not re.fullmatch(r'[1-9A-HJ-NP-Za-km-z]{32,44}',a): continue
            if any(d.get(k) is not None and float(d[k])<v for k,v in [('winrate',0.7),('holdMins',1),('pnl',0),('trades',30)]): continue
            if m.get('pnl') is not None and float(m['pnl'])<=0: continue
            if re.search(r'bot|sniper',str(w.get('tag','')),re.I): continue
        except (ValueError,TypeError,KeyError): continue
        result.append((a,'snapshot',{}))
    return result

def auto_cycle64():
    if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free < 64*1048576:
        return 'Paused: less than 64 MiB free',0,0
    rows=[]; reports=[]
    try:
        d=dedge_top_wallets()
        if isinstance(d,tuple): raise ValueError(d[0].get('error','dEdge unavailable'))
        if not isinstance(d,dict): raise ValueError('dEdge unavailable')
        for w in d['wallets']:
            try:
                if 70<=float(w['win_rate_percent'])<=100 and float(w['hold_p50_s'])>=60 and float(w['realized_sol_7d'])>0: rows.append((w['wallet_address'],'dedge',w))
            except (ValueError,TypeError,KeyError): pass
        reports.append('dEdge screened')
    except Exception as e: reports.append('dEdge failed: '+(str(e)[:160] if isinstance(e,ValueError) else type(e).__name__))
    if auto_state64()[0]:
        for period, order in [('7d','winrate'),('30d','winrate'),('7d','pnl')]:
            if not auto_state64()[0]: break
            try:
                r=scraper.get(f'https://gmgn.ai/defi/quotation/v1/rank/sol/wallets/{period}?orderby={order}&direction=desc&limit=200',timeout=15,headers=HEADERS,allow_redirects=False)
                r.raise_for_status(); d=r.json(); rank=(d.get('data') or {}).get('rank',d.get('rank'))
                if not isinstance(rank,list): raise ValueError('rank missing')
                for w in rank:
                    a=w.get('wallet_address') or w.get('address')
                    if isinstance(a,str) and re.fullmatch(r'[1-9A-HJ-NP-Za-km-z]{32,44}',a): rows.append((a,'gmgn',w if period=='7d' else {}))
                reports.append(f'GMGN {period}/{order}: {len(rank)}')
            except Exception as e: reports.append('GMGN failed: '+(str(e)[:100] if isinstance(e,ValueError) else type(e).__name__))
    with contextlib.closing(auto_db64()) as db, db:
        if not db.execute('SELECT enabled FROM auto64_state WHERE id=1').fetchone()[0]: return 'Stopped',0,0
        count=db.execute('SELECT COUNT(*) FROM auto64_queue').fetchone()[0]
        try:
            seeds=snapshot_seeds64(db)
            known={r[0] for r in db.execute('SELECT address FROM auto64_queue')}
            live={r[0] for r in rows}
            fresh=[r for r in seeds if r[0] not in known and r[0] not in live][:25]
            rows.extend(fresh)
            reports.append('Snapshot eligible seeds: '+str(len(seeds))+'; new batch: '+str(len(fresh)))
        except Exception as e: reports.append('Snapshot error: '+type(e).__name__)
        added=duplicates=0
        for a,s,w in rows:
            exists=db.execute('SELECT source FROM auto64_queue WHERE address=?',(a,)).fetchone()
            if exists:
                duplicates+=1
                if w and (s=='dedge' or exists[0]!='dedge'):
                    db.execute('UPDATE auto64_queue SET source=?,seen=?,payload=? WHERE address=?',(s,time.time(),json.dumps(w),a))
                continue
            if count>=10000: continue
            cur=db.execute('INSERT OR IGNORE INTO auto64_queue VALUES (?,?,?,?)',(a,s,time.time(),json.dumps(w)))
            count+=cur.rowcount
            added+=cur.rowcount
            duplicates+=1-cur.rowcount
    return '; '.join(reports)+'; queue '+str(count),added,duplicates

def auto_review65():
    if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free < 64*1048576: return
    with contextlib.closing(auto_db64()) as db:
        row=db.execute("SELECT q.address FROM auto64_queue q LEFT JOIN auto65_review r ON q.address=r.address WHERE r.checked IS NULL OR r.checked<? ORDER BY COALESCE(r.checked,0),q.address LIMIT 1",(time.time()-86400,)).fetchone()
    if not row: return
    addr=row[0]
    result=check_creator(addr)
    if result.get('dev_paused'): return
    status=result.get('dev_status','unknown')
    with contextlib.closing(auto_db64()) as db, db:
        db.execute('INSERT OR REPLACE INTO auto65_review VALUES (?,?,?,?)',(addr,time.time(),status,str(result.get('dev_reason',''))[:200]))

def auto_loop64():
    while True:
        try:
            with open(DB_PATH+'.auto64.lock','a') as lock:
                try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
                except BlockingIOError: time.sleep(10); continue
                enabled,last,_=auto_state64()
                if enabled and time.time()-last>=900:
                    with contextlib.closing(auto_db64()) as db, db: db.execute('UPDATE auto64_state SET started=? WHERE id=1',(time.time(),))
                    try: report,added,duplicates=auto_cycle64()
                    except Exception as e:
                        app.logger.exception('Discovery cycle failed'); report,added,duplicates='Cycle failed: '+type(e).__name__,0,0
                    with contextlib.closing(auto_db64()) as db, db: db.execute('UPDATE auto64_state SET last=?,report=?,cycles=cycles+1,added=?,duplicates=?,started=0 WHERE id=1',(time.time(),report,added,duplicates))
                if enabled:
                    auto_review65()
                    auto_cross68()
                    auto_helius70()
        except Exception: app.logger.exception('V64E discovery failed')
        time.sleep(10)

def screen66(source, w):
    def num(*keys):
        for k in keys:
            v=w.get(k)
            if v is not None and not isinstance(v,bool):
                try:
                    n=float(v)
                    if __import__('math').isfinite(n): return n
                except (ValueError,TypeError): pass
        return None
    if source=='dedge':
        wr=num('win_rate_percent'); hold=num('hold_p50_s'); profit=num('realized_sol_7d'); trades=num('trades_closed')
    else:
        wr=num('winrate_7d','winrate'); wr=wr*100 if wr is not None and 0<wr<=1 else None
        hold=num('avg_holding_period_7d','avg_holding_peroid'); profit=num('realized_profit_7d','realized_profit')
        b=num('buy_7d'); s=num('sell_7d'); trades=b+s if b is not None and s is not None else None
    checks=[(wr,70,'win rate'),(hold,60,'holding'),(profit,0,'profit'),(trades,30,'trades')]
    if source=='dedge':
        checks.append((num('tokens_traded'),10,'tokens'))
        age=num('last_trade_age_hours')
    else:
        checks.append((num('realized_profit_30d'),0,'profit'))
        last=num('last_active_timestamp')
        age=(time.time()-last)/3600 if last is not None else None
    failed_extra=[]
    if age is not None and not 0<=age<=48: failed_extra.append('activity')
    tags=w.get('tags')
    if isinstance(tags,list) and any(re.search(r'bot|sniper',str(t),re.I) for t in tags): failed_extra.append('bot/sniper')
    if source=='dedge' and w.get('followable') is False: failed_extra.append('not followable')
    failed=failed_extra+[name for v,m,name in checks if v is not None and (v<m or (name=='profit' and v==0) or (name=='win rate' and v>100))]
    missing=[name for v,m,name in checks if v is None]+(['activity'] if age is None else [])
    return ('rejected',', '.join(failed)) if failed else ('missing',', '.join(missing)) if missing else ('prequalified','Helius verification pending')

def cross68(payload):
    if not isinstance(payload,dict) or payload.get('code') != 0: return 'missing','GMGN response unavailable'
    d=payload.get('data')
    if not isinstance(d,dict): return 'missing','GMGN data unavailable'
    candidates=[]
    for path,obj in [('data',d)]+[(k,d[k]) for k in ('7d','stat','stats','profit_stat') if isinstance(d.get(k),dict)]:
        for key in ('winrate_7d','winrate','win_rate'):
            v=obj.get(key)
            try:
                if isinstance(v,bool): continue
                wr=float(v)
                if not 0<wr<=1: continue # zero is ambiguous without corroboration
                candidates.append((wr,path+'.'+key))
            except (ValueError,TypeError): pass
    if not candidates: return 'missing','No nonzero verified rate; keys: '+','.join(str(k) for k in list(d)[:25])
    if max(x[0] for x in candidates)-min(x[0] for x in candidates)>0.005: return 'missing','Conflicting rate fields'
    wr,path=candidates[0]
    return ('rejected' if wr<0.70 else 'clear'), 'GMGN 7d win rate %.2f%% (%s)'%(wr*100,path)

def auto_cross68():
    if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free < 64*1048576: return
    with contextlib.closing(auto_db64()) as db:
        rows=db.execute("SELECT q.address,q.source,q.payload FROM auto64_queue q JOIN auto65_review r ON q.address=r.address LEFT JOIN auto71_cross c ON q.address=c.address WHERE r.status='clear' AND r.checked>=? AND (c.checked IS NULL OR c.checked<?) ORDER BY COALESCE(c.checked,0),q.address",(time.time()-86400,time.time()-900)).fetchall()
    for addr,source,payload in rows:
        try:
            if screen66(source,json.loads(payload))[0]=='rejected': continue
        except (ValueError,TypeError,AttributeError): continue
        status,reason='missing','No verified GMGN 7d win rate'
        merged={}
        attempts=[]; rates=[]
        for label,url in [('stat',f'https://gmgn.ai/api/v1/wallet_stat/sol/{addr}/7d'),('profit',f'https://gmgn.ai/pf/api/v1/wallet/sol/{addr}/profit_stat/7d'),('legacy',f'https://gmgn.ai/defi/quotation/v1/wallet_stat/sol/{addr}?period=7d')]:
            try:
                r=scraper.get(url,timeout=10,headers=HEADERS,allow_redirects=False)
                r.raise_for_status(); j=r.json(); d=j.get('data')
                if isinstance(d,dict) and (d.get('wallet_address') or d.get('address') or addr)!=addr: raise ValueError('address mismatch')
                st,why=cross68(j)
                if j.get('code')==0 and isinstance(d,dict):
                    for key in ('winrate_7d','winrate','avg_holding_period_7d','avg_holding_peroid','realized_profit_7d','realized_profit','buy_7d','sell_7d','realized_profit_30d','last_active_timestamp'):
                        if key in ('winrate','avg_holding_peroid','realized_profit'): continue
                        if d.get(key) is not None and d.get(key) not in (0,'0','0.0','') and (key not in merged or merged[key]==0): merged[key]=d[key]
                attempts.append(label+' HTTP '+str(r.status_code)+': '+why)
                if st!='missing': rates.append((st,why))
                # Check all available endpoints; do not stop at an ambiguous response.
                time.sleep(0.65)
            except Exception as e:
                code=getattr(getattr(e,'response',None),'status_code',None)
                attempts.append(label+': '+type(e).__name__+' HTTP '+str(code))
                if code in (403,429): break
        if rates:
            status,reason=next((x for x in rates if x[0]=='rejected'),rates[-1])
        reason=('; '.join(attempts))[:500]
        with contextlib.closing(auto_db64()) as db, db:
            db.execute('INSERT OR REPLACE INTO auto71_cross VALUES (?,?,?,?)',(addr,time.time(),status,reason))
            if merged: db.execute('INSERT OR REPLACE INTO auto71_metrics VALUES (?,?,?)',(addr,time.time(),json.dumps(merged)))
        break

def eligible_n(source, payload, cross):
    if cross == 'rejected': return False
    status, reason = screen66(source, payload)
    if status == 'prequalified': return True
    return status == 'missing' and set(reason.split(', ')) <= {'win rate', 'holding'}

def auto_helius70():
    # No automatic network calls until explicitly configured, with a separate
    # verified per-request credit upper bound and daily request limit.
    if os.environ.get('SOLSCOPE_AUTO_HELIUS','0') != '1': return
    try:
        cap=int(os.environ.get('SOLScope_HELIUS_DAILY_REQUESTS','0'))
        cost=int(os.environ.get('SOLSCOPE_HELIUS_CREDIT_UPPER_BOUND','0'))
    except ValueError: return
    if cap<=0 or cost<=0 or cap*cost>10000 or shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free < 80*1048576: return
    with contextlib.closing(auto_db64()) as db, db:
        db.execute('CREATE TABLE IF NOT EXISTS auto70_sample (address TEXT PRIMARY KEY, checked REAL, status TEXT, reason TEXT)')
        rows=db.execute("SELECT q.address,q.source,q.payload,COALESCE(c.status,'missing'),m.payload FROM auto64_queue q JOIN auto65_review r ON q.address=r.address LEFT JOIN auto71_cross c ON q.address=c.address LEFT JOIN auto71_metrics m ON q.address=m.address AND m.checked>=? LEFT JOIN auto70_sample h ON q.address=h.address WHERE r.status='clear' AND r.checked>=? AND h.address IS NULL ORDER BY q.address",(time.time()-3600,time.time()-86400)).fetchall()
        for addr,source,payload,cross,extra in rows:
            try:
                w=json.loads(payload)
                if extra and source!='dedge': w.update({k:v for k,v in json.loads(extra).items() if v is not None})
                if not eligible_n(source,w,cross): continue
            except (ValueError,TypeError,AttributeError): continue
            break
        else: return
        if not auto_state64()[0]: return
        db.execute('INSERT OR IGNORE INTO auto70_sample VALUES (?,?,?,?)',(addr,time.time(),'missing','Attempt reserved; no automatic retry'))
    with app.test_request_context('/api/helius/analyze',query_string={'addr':addr,'strict60':'1','auto_n':'1'}):
        result=helius_analyze()
    if isinstance(result,tuple): result=result[0]
    status,reason=sample70(result)
    with contextlib.closing(auto_db64()) as db, db:
        db.execute('INSERT OR REPLACE INTO auto70_sample VALUES (?,?,?,?)',(addr,time.time(),status,reason))

def sample70(r):
    if not isinstance(r,dict) or r.get('error'): return 'missing',str(r.get('error','Invalid response') if isinstance(r,dict) else 'Invalid response')[:200]
    if r.get('dev_status')!='clear': return 'missing','Dev not clear'
    if r.get('strict_stop40') or r.get('verified_fast40'): return 'rejected','Verified fast sale'
    if r.get('profit_status')!='sample_only' or r.get('profit_tokens',0)<20 or r.get('analysis_status')!='sample_only' or r.get('profit_coverage_pct')!=100 or r.get('match_coverage_pct')!=100: return 'missing','Incomplete sample'
    wr=r.get('profit_win_rate'); hold=r.get('min_full_match_hold_seconds'); pnl=r.get('profit_pnl_sol')
    if None in (wr,hold,pnl): return 'missing','Missing metrics'
    if wr<70 or hold<60 or pnl<=0: return 'rejected','Sample thresholds failed'
    return 'sample_pass','Sample passed; full 7d verification still required'

@app.route('/api/v64/auto',methods=['GET','POST'])
def auto_api64():
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.headers.get('X-Storage-Token',''),secret): return {'error':'Storage token required'},403
    with contextlib.closing(auto_db64()) as db, db:
        if request.method=='POST':
            action=(request.get_json(silent=True) or {}).get('action')
            if action not in ('start','stop'): return {'error':'Invalid action'},400
            db.execute('UPDATE auto64_state SET enabled=?,last=CASE WHEN ? THEN 0 ELSE last END WHERE id=1',(int(action=='start'),int(action=='start') and not db.execute('SELECT enabled FROM auto64_state WHERE id=1').fetchone()[0]))
        enabled,last,report=db.execute('SELECT enabled,last,report FROM auto64_state WHERE id=1').fetchone()
        count=db.execute('SELECT COUNT(*) FROM auto64_queue').fetchone()[0]
        cycles,added,duplicates,started=db.execute('SELECT cycles,added,duplicates,started FROM auto64_state WHERE id=1').fetchone()
        review=dict(db.execute('SELECT status,COUNT(*) FROM auto65_review WHERE checked>=? GROUP BY status',(time.time()-86400,)).fetchall())
        screening={'rejected':0,'missing':0,'prequalified':0,'cross_pending':0,'cross_rejected':0,'cross_missing':0}
        shortlist=[]
        reasons={}
        for address,source,payload in db.execute("SELECT q.address,q.source,q.payload FROM auto64_queue q JOIN auto65_review r ON q.address=r.address WHERE r.status='clear' AND r.checked>=?",(time.time()-86400,)):
            try: status,reason=screen66(source,json.loads(payload))
            except (ValueError,TypeError,AttributeError): status,reason='missing','Invalid payload'
            if status=='missing' and source!='dedge':
                extra=db.execute('SELECT payload FROM auto71_metrics WHERE address=? AND checked>=?',(address,time.time()-3600)).fetchone()
                if extra:
                    combined=json.loads(payload); combined.update(json.loads(extra[0])); status,reason=screen66('gmgn',combined)
            if status=='prequalified':
                cross=db.execute('SELECT status,reason FROM auto71_cross WHERE address=? AND checked>=?',(address,time.time()-3600)).fetchone()
                if not cross: status='cross_pending'
                elif cross[0]!='clear': status='cross_rejected' if cross[0]=='rejected' else 'cross_missing'
                else: reason=cross[1]
                if status=='cross_pending': reason='Awaiting GMGN verification'
                elif status in ('cross_missing','cross_rejected'): reason=cross[1]
            if status in ('rejected','missing'):
                for item in reason.split(', '): reasons[item]=reasons.get(item,0)+1
            screening[status]+=1
            if status=='prequalified' and len(shortlist)<100: shortlist.append({'address':address,'source':source})
    with contextlib.closing(auto_db64()) as db:
        cross_detail=db.execute('SELECT status,reason FROM auto71_cross ORDER BY checked DESC LIMIT 1').fetchone()
    if cross_detail: report += '; GMGN check: '+cross_detail[0]+' — '+cross_detail[1]
    with contextlib.closing(analysis_db()) as db:
        used=db.execute('SELECT COUNT(*) FROM usage WHERE at>?',(time.time()-86400,)).fetchone()[0]
    with contextlib.closing(auto_db64()) as db:
        db.execute('CREATE TABLE IF NOT EXISTS auto70_sample (address TEXT PRIMARY KEY, checked REAL, status TEXT, reason TEXT)')
        samples=dict(db.execute('SELECT status,COUNT(*) FROM auto70_sample GROUP BY status').fetchall())
    return {'helius_samples':samples,'helius_auto':os.environ.get('SOLSCOPE_AUTO_HELIUS','0')=='1','version':'V64N','metric_reasons':reasons,'screening':screening,'shortlist':shortlist,'review':review,'cycles':cycles,'added':added,'duplicates':duplicates,'started':started,'server_now':time.time(),'free_bytes':shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free,'enabled':bool(enabled),'last':last,'report':report,'queued':count,'interval_seconds':900,'helius_requests':used}

@app.route('/api/helius/probe5', methods=['GET','POST'])
def helius_probe5():
    addr='2vxDwiGmTnHqBFXX4KQEZEPLyKYpGDnEuZDfx9tpdpmC'
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>One-wallet Helius test (max 5 requests, once)</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run test</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    key=parse_qs(urlsplit(os.environ.get('HELIUS_RPC_URL','')).query).get('api-key',[''])[0]
    if not key: return {'error':'Helius key missing'},503
    with _analysis_lock:
        txs=[]; seen=set(); before=None; attempts=0; stop='five-page limit'
        for i in range(5):
            with analysis_db() as db:
                db.execute('BEGIN IMMEDIATE')
                db.execute('CREATE TABLE IF NOT EXISTS probe5_usage (id INTEGER PRIMARY KEY, attempts INTEGER)')
                row=db.execute('SELECT attempts FROM probe5_usage WHERE id=1').fetchone()
                if i==0 and row: return {'error':'Test already started; no repeat requests','previous_attempts':row[0]},409
                try: cap=int(os.environ.get('SOLScope_HELIUS_DAILY_REQUESTS','0'))
                except ValueError: cap=0
                used=db.execute('SELECT COUNT(*) FROM usage WHERE at>?',(time.time()-86400,)).fetchone()[0]
                if used>=cap: stop='daily budget reached or not configured'; break
                if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free<64*1024*1024: stop='storage safety threshold'; break
                db.execute('INSERT OR REPLACE INTO probe5_usage VALUES (1,?)',(i+1,))
                db.execute('INSERT INTO usage VALUES (?,?)',(time.time(),'enhanced_transactions'))
            attempts+=1
            params={'api-key':key,'limit':100}
            if before: params['before']=before
            try:
                r=requests.get(f'https://api.helius.xyz/v0/addresses/{addr}/transactions',params=params,timeout=(5,20),allow_redirects=False)
                if r.status_code!=200: stop=f'HTTP {r.status_code}'; break
                batch=r.json()
                if not isinstance(batch,list): stop='invalid response'; break
                for t in batch[:100]:
                    if isinstance(t,dict) and t.get('signature') and t['signature'] not in seen:
                        seen.add(t['signature']); txs.append(t)
                if len(batch)<100: stop='end of history'; break
                cursor=batch[-1].get('signature')
                if not cursor or cursor==before: stop='invalid cursor'; break
                before=cursor
            except (requests.RequestException,ValueError,TypeError,AttributeError): stop='request or response error'; break
        result={'wallet':addr,'requests_attempted':attempts,'transactions':len(txs),'stop':stop,'diagnostic_only':True,'cache_unchanged':True}
        if txs:
            a=analyze_sample(addr,txs)
            result.update({k:a.get(k) for k in ('analysis_status','profit_status','profit_win_rate','profit_tokens','profit_coverage_pct','match_coverage_pct','avg_hold_seconds','median_hold_seconds','min_full_match_hold_seconds','oldest_timestamp','newest_timestamp','profit_exclusion_reasons','unmatched_sells')})
        return result

@app.route('/api/helius/probe-swap', methods=['GET','POST'])
def helius_probe_swap():
    addr='2vxDwiGmTnHqBFXX4KQEZEPLyKYpGDnEuZDfx9tpdpmC'
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>SWAP comparison (max 2 requests, once)</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run test</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    key=parse_qs(urlsplit(os.environ.get('HELIUS_RPC_URL','')).query).get('api-key',[''])[0]
    if not key: return {'error':'Helius key missing'},503
    with _analysis_lock:
        with analysis_db() as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute('CREATE TABLE IF NOT EXISTS probe_swap_once (id INTEGER PRIMARY KEY)')
            if db.execute('SELECT id FROM probe_swap_once WHERE id=1').fetchone(): return {'error':'Test already reserved'},409
            try: cap=int(os.environ.get('SOLScope_HELIUS_DAILY_REQUESTS','0'))
            except ValueError: cap=0
            used=db.execute('SELECT COUNT(*) FROM usage WHERE at>?',(time.time()-86400,)).fetchone()[0]
            if used+2>cap: return {'error':'Need two remaining daily requests','used':used,'cap':cap},429
            if shutil.disk_usage(os.path.dirname(os.path.abspath(DB_PATH))).free<64*1024*1024: return {'error':'Storage safety threshold'},507
            db.execute('INSERT INTO probe_swap_once VALUES (1)')
            db.executemany('INSERT INTO usage VALUES (?,?)',[(time.time(),'enhanced_transactions')]*2)
        out={'wallet':addr,'reserved_requests':2,'requests_attempted':0,'diagnostic_only':True,'cache_unchanged':True}
        for label in ('unfiltered','swap'):
            params={'api-key':key,'limit':100}
            if label=='swap': params['type']='SWAP'
            out['requests_attempted']+=1
            try:
                r=requests.get(f'https://api.helius.xyz/v0/addresses/{addr}/transactions',params=params,timeout=(5,20),allow_redirects=False)
                d={'http':r.status_code}; out[label]=d
                if r.status_code!=200: break
                batch=r.json()
                if not isinstance(batch,list): d['error']='Invalid response'; break
                rows=[t for t in batch if isinstance(t,dict)]
                types={}; times=[]
                for t in rows:
                    typ=str(t.get('type','UNKNOWN')); types[typ]=types.get(typ,0)+1
                    if isinstance(t.get('timestamp'),(int,float)): times.append(t['timestamp'])
                d.update(count=len(rows),types=types,swap_count=types.get('SWAP',0),span_seconds=max(times)-min(times) if times else None,oldest=min(times) if times else None,newest=max(times) if times else None)
            except (requests.RequestException,ValueError,TypeError): out[label]={'error':'Request or response error'}; break
        return out

@app.route('/api/helius/cache-audit', methods=['GET','POST'])
def cache_audit_p():
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>Offline cache audit (0 Helius requests)</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run audit</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    from collections import Counter
    totals=Counter(); types=Counter(); statuses=Counter(); errors=0
    with contextlib.closing(sqlite3.connect(DB_PATH)) as db:
        db.execute('PRAGMA query_only=ON')
        for addr,raw in db.execute('SELECT addr,txs FROM raw_samples'):
            totals['wallets']+=1
            try:
                txs=json.loads(raw)
                for t in txs:
                    if not isinstance(t,dict): continue
                    totals['transactions']+=1
                    types[str(t.get('type') or 'UNKNOWN')]+=1
                    for field in ('accountData','tokenTransfers','nativeTransfers','instructions'):
                        if t.get(field): totals[field]+=1
                    if (t.get('events') or {}).get('swap'): totals['swap_events']+=1
                    if any(v.get('userAccount')==addr for a in (t.get('accountData') or []) for v in (a.get('tokenBalanceChanges') or [])): totals['wallet_balance_changes']+=1
                    if any(addr in (v.get('fromUserAccount'),v.get('toUserAccount')) for v in (t.get('tokenTransfers') or [])): totals['wallet_token_transfers']+=1
                a=analyze_sample(addr,txs)
                statuses[str(a.get('analysis_status'))]+=1
                if a.get('profit_win_rate') is not None: totals['wallets_with_win_rate']+=1
                if a.get('avg_hold_seconds') is not None: totals['wallets_with_hold']+=1
            except (ValueError,TypeError,KeyError,AttributeError,ArithmeticError): errors+=1
    return {'helius_requests':0,'read_only':True,'counts':dict(totals),'types':dict(types),'analysis_statuses':dict(statuses),'sample_errors':errors}

def candidate_q(addr,t):
    # Diagnostic only: corroborated opposite token/quote legs on known DEX.
    if t.get('type')!='UNKNOWN' or t.get('transactionError') or t.get('source') not in {'JUPITER','RAYDIUM','PUMP_AMM','PUMP_FUN','ORCA','METEORA'}: return False
    if t.get('feePayer')!=addr: return False
    b=defaultdict(Decimal); tr=defaultdict(Decimal)
    for a in t.get('accountData') or []:
        for v in a.get('tokenBalanceChanges') or []:
            if v.get('userAccount')==addr and v.get('mint'):
                r=v['rawTokenAmount']; b[v['mint']]+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
    for v in t.get('tokenTransfers') or []:
        if not v.get('mint') or v.get('tokenAmount') is None: continue
        n=Decimal(str(v['tokenAmount']))
        if v.get('toUserAccount')==addr: tr[v['mint']]+=n
        if v.get('fromUserAccount')==addr: tr[v['mint']]-=n
    b={m:n for m,n in b.items() if n}; tr={m:n for m,n in tr.items() if n}
    sol='So11111111111111111111111111111111111111112'
    stable={'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v','Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'}
    if b!=tr or len(b)!=2 or sol not in b or any(m in stable for m in b): return False
    if any(addr in (v.get('fromUserAccount'),v.get('toUserAccount')) for v in t.get('nativeTransfers') or []): return False
    a,q=b.values(); return a*q<0

@app.route('/api/helius/compare-q',methods=['GET','POST'])
def compare_q():
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>V64Q offline comparison</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run comparison</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    from collections import Counter
    totals=Counter(); old=Counter(); new=Counter(); errors=0
    with contextlib.closing(sqlite3.connect(DB_PATH)) as db:
        db.execute('PRAGMA query_only=ON')
        for addr,raw in db.execute('SELECT addr,txs FROM raw_samples'):
            try:
                txs=json.loads(raw); modified=[]; count=0
                for t in txs:
                    if isinstance(t,dict) and candidate_q(addr,t):
                        modified.append(dict(t,type='SWAP')); count+=1
                    else: modified.append(t)
                a=analyze_sample(addr,txs); z=analyze_sample(addr,modified) if count else a
                totals['wallets']+=1; totals['candidate_transactions']+=count; totals['wallets_with_candidates']+=bool(count)
                for r,c in ((a,old),(z,new)):
                    c['win_rate_available']+=r.get('profit_win_rate') is not None
                    c['hold_available']+=r.get('avg_hold_seconds') is not None
                    c['profit_tokens']+=r.get('profit_tokens',0)
                    c['matched_sells']+=r.get('matched_sells',0)
                    c[str(r.get('analysis_status'))]+=1
            except (ValueError,TypeError,KeyError,AttributeError,ArithmeticError): errors+=1
    return {'version':'V64Q','diagnostic_only':True,'read_only':True,'helius_requests':0,'counts':dict(totals),'old':dict(old),'experimental':dict(new),'sample_errors':errors,'warning':'Candidate swaps are heuristic, not verified; no qualification or production changes.'}

@app.route('/api/helius/audit-r',methods=['GET','POST'])
def audit_r():
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>V64R offline profit audit</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run audit</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    from collections import Counter
    summary=Counter(); reasons={}; quotes={}; errors=0
    with contextlib.closing(sqlite3.connect(DB_PATH)) as db:
        db.execute('PRAGMA query_only=ON')
        for addr,raw in db.execute('SELECT addr,txs FROM raw_samples'):
            try:
                txs=json.loads(raw); a=analyze_sample(addr,txs)
                summary['wallets']+=1
                summary['insufficient_data']+=a.get('analysis_status')=='insufficient_data'
                summary['any_quote_rate']+=any(x is not None for x in [a.get('profit_win_rate')]+[q.get('win_rate') for q in a.get('profit_quote_samples',{}).values()])
                for name,q in [('SOL',{'tokens':a.get('profit_tokens',0),'win_rate':a.get('profit_win_rate'),'exclusions':a.get('profit_exclusion_reasons',{}),'mint_audit':a.get('profit_mint_audit',[])})]+list(a.get('profit_quote_samples',{}).items()):
                    c=quotes.setdefault(name,Counter()); r=reasons.setdefault(name,Counter())
                    c['wallets_with_rate']+=q.get('win_rate') is not None
                    c['included_mints']+=q.get('tokens',0)
                    for m in q.get('mint_audit',[]):
                        c['excluded_mints_with_matched_sales']+=bool(m.get('matched_sales'))
                        c['excluded_matched_sales']+=m.get('matched_sales',0)
                    r.update(q.get('exclusions',{}))
            except (ValueError,TypeError,KeyError,AttributeError,ArithmeticError): errors+=1
    return {'version':'V64R','read_only':True,'helius_requests':0,'summary':dict(summary),'quotes':quotes,'exclusion_mint_counts':reasons,'sample_errors':errors,'warning':'Counts overlap across quotes and reasons; matched sales are not verified full-history profit. No qualification changes.'}

def profit_sample_quote_s(addr, txs, quote=None):
    # Conservative SOL-only FIFO accounting; exclude ambiguous mints entirely.
    sol='So11111111111111111111111111111111111111112'
    stable={'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v','Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'}
    lots=defaultdict(deque); totals=defaultdict(lambda:[Decimal(0),Decimal(0)])
    bad=set(); reasons=defaultdict(set); sold=set(); sale_count=defaultdict(int); ambiguous_swaps=0; fallback_swaps=0
    def unknown_inventory(m,n):
        if n>0: lots[m].append([n,None])
        else:
            remaining=-n
            while remaining>0 and lots[m]:
                lot=lots[m][0]; used=min(remaining,lot[0]); remaining-=used; lot[0]-=used
                if not lot[0]: lots[m].popleft()
    valid=[t for t in txs if isinstance(t,dict) and isinstance(t.get('timestamp'),(int,float)) and not t.get('transactionError')]
    for t in sorted(reversed(valid),key=lambda t:t['timestamp']):
        event=(t.get('events') or {}).get('swap') or {}; d=defaultdict(Decimal)
        for a in t.get('accountData') or []:
            for v in a.get('tokenBalanceChanges') or []:
                if v.get('userAccount')==addr and v.get('mint'):
                    r=v.get('rawTokenAmount') or {}; d[v['mint']]+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
        # Transfer fallback only for detecting unsupported inventory changes.
        tr=defaultdict(Decimal)
        for v in t.get('tokenTransfers') or []:
            if not v.get('mint') or v.get('tokenAmount') is None: continue
            n=Decimal(str(v['tokenAmount']))
            if v.get('toUserAccount')==addr: tr[v['mint']]+=n
            if v.get('fromUserAccount')==addr: tr[v['mint']]-=n
        for m,n in tr.items():
            if m not in d: d[m]=n
        assets={m:n for m,n in d.items() if n and m!=sol and m not in stable}
        if not assets:
            if t.get('type')=='SWAP' or event: ambiguous_swaps+=1
            continue
        for m,n in assets.items():
            if n<0 and (event or t.get('type')=='SWAP'): sold.add(m)
        # Require explicit swap event and exactly one non-quote asset.
        q=Decimal(0); legs=[]
        for field,sign in [('nativeInput',-1),('nativeOutput',1)]:
            v=event.get(field) or {}
            if quote is None and v.get('account')==addr and v.get('amount') is not None: legs.append(sign*Decimal(str(v['amount']))/Decimal(10**9))
        for field,sign in [('tokenInputs',-1),('tokenOutputs',1)]:
            for v in event.get(field) or []:
                if v.get('userAccount')==addr and v.get('mint')==(quote or sol):
                    r=v.get('rawTokenAmount') or {}; legs.append(sign*Decimal(r['tokenAmount']).scaleb(-int(r['decimals'])))
        if len(legs)==1: q=legs[0]
        if quote is not None and event and len(assets)==1 and t.get('source') in ('JUPITER','RAYDIUM') and d.get(quote) and d.get(quote)==tr.get(quote) and not d.get(sol) and not any((event.get(f) or {}).get('account')==addr and (event.get(f) or {}).get('amount') not in (None,0,'0') for f in ('nativeInput','nativeOutput')):
            q=d[quote]
        fallback=False
        # Diagnostic-only stablecoin fallback: both wallet balance and transfer legs agree.
        if quote is not None and t.get('type')=='SWAP' and t.get('source') in ('JUPITER','RAYDIUM') and len(assets)==1 and not d.get(sol) and not any(d.get(x) for x in stable if x!=quote):
            m0,n0=next(iter(assets.items()))
            actual=defaultdict(Decimal)
            for a in t.get('accountData') or []:
                for v in a.get('tokenBalanceChanges') or []:
                    if v.get('userAccount')==addr and v.get('mint') in (m0,quote):
                        r=v['rawTokenAmount']; actual[v['mint']]+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
            q0=actual[quote]
            native_event=any((event.get(f) or {}).get('account')==addr and (event.get(f) or {}).get('amount') not in (None,0,'0') for f in ('nativeInput','nativeOutput'))
            if not native_event and actual[m0]==n0==tr.get(m0) and q0 and q0==tr.get(quote) and q0*n0<0:
                q=q0; fallback=True; fallback_swaps+=1
        if quote is None and not event and t.get('type')=='SWAP' and len(assets)==1 and not any(d.get(x) for x in stable):
            m0,n0=next(iter(assets.items()))
            # Require independently reported wallet token balance change and matching transfer.
            balance_qty=sum((Decimal(v['rawTokenAmount']['tokenAmount']).scaleb(-int(v['rawTokenAmount']['decimals'])) for a in t.get('accountData') or [] for v in a.get('tokenBalanceChanges') or [] if v.get('userAccount')==addr and v.get('mint')==m0),Decimal(0))
            # Only unambiguous wrapped SOL transfers; native SOL may include rent/tips.
            q0=d.get(sol,Decimal(0))
            # Pump AMM wrapped account can close in the same transaction.
            if t.get('source')=='PUMP_AMM' and not q0:
                q0=tr.get(sol,Decimal(0))
            if balance_qty==n0==tr.get(m0) and q0 and q0==tr.get(sol) and q0*n0<0 and (t.get('source')=='PUMP_AMM' or not any(addr in (v.get('fromUserAccount'),v.get('toUserAccount')) for v in t.get('nativeTransfers') or [])):
                q=q0; fallback=True; fallback_swaps+=1
        if quote is None and not event and not fallback and t.get('type')=='SWAP' and len(assets)==1 and not d.get(sol) and not any(d.get(x) for x in stable):
            m0,n0=next(iter(assets.items()))
            balance_qty=sum((Decimal(v['rawTokenAmount']['tokenAmount']).scaleb(-int(v['rawTokenAmount']['decimals'])) for a in t.get('accountData') or [] for v in a.get('tokenBalanceChanges') or [] if v.get('userAccount')==addr and v.get('mint')==m0),Decimal(0))
            native_legs=[]
            for v in t.get('nativeTransfers') or []:
                if v.get('fromUserAccount')==addr and v.get('toUserAccount')!=addr: native_legs.append(-Decimal(str(v.get('amount') or 0)))
                elif v.get('toUserAccount')==addr and v.get('fromUserAccount')!=addr: native_legs.append(Decimal(str(v.get('amount') or 0)))
            native_changes=[Decimal(str(a['nativeBalanceChange'])) for a in t.get('accountData') or [] if a.get('account')==addr and a.get('nativeBalanceChange') is not None]
            fee0=Decimal(str(t.get('fee') or 0)) if t.get('feePayer')==addr else Decimal(0)
            if balance_qty==n0==tr.get(m0) and len(native_legs)==1 and len(native_changes)==1 and native_changes[0]==native_legs[0]-fee0 and native_legs[0]*n0<0:
                q=native_legs[0]/Decimal(10**9); fallback=True; fallback_swaps+=1
        if (not event and not fallback) or len(assets)!=1 or not q or (any(d.get(m) for m in stable) if quote is None else (d.get(sol) or any(d.get(m) for m in stable if m!=quote) or d.get(quote)!=q)):
            bad.update(assets)
            reason = ('missing_swap_event' if t.get('type')=='SWAP' else 'non_swap_inventory_change') if not event else 'multiple_assets' if len(assets)!=1 else 'missing_or_multiple_sol_legs' if not q else 'stablecoin_leg'
            for m in assets:
                reasons[reason].add(m)
                if t.get('type')=='TRANSFER' and not event: reasons['direct_inventory_transfer'].add(m)
            # Keep inventory chronology even when cost or proceeds are unknown.
            for m,n in assets.items():
                if n>0: lots[m].append([n,None])
                else:
                    remaining=-n
                    while remaining>0 and lots[m]:
                        lot=lots[m][0]; used=min(remaining,lot[0]); remaining-=used; lot[0]-=used
                        if not lot[0]: lots[m].popleft()
            continue
        m,n=next(iter(assets.items()))
        # Require matching explicit token leg, not merely a transfer in the same transaction.
        field='tokenOutputs' if n>0 else 'tokenInputs'; event_qty=Decimal(0)
        for v in event.get(field) or []:
            if v.get('userAccount')==addr and v.get('mint')==m:
                r=v.get('rawTokenAmount') or {}; event_qty+=Decimal(r['tokenAmount']).scaleb(-int(r['decimals']))
        if n*q>=0 or (not fallback and event_qty!=abs(n)): bad.add(m); reasons['token_leg_mismatch'].add(m); unknown_inventory(m,n); continue
        if t.get('feePayer')==addr and t.get('fee') is None: bad.add(m); reasons['missing_fee'].add(m); unknown_inventory(m,n); continue
        fee=Decimal(str(t.get('fee') or 0))/Decimal(10**9) if quote is None and t.get('feePayer')==addr else Decimal(0)
        if n>0: lots[m].append([n,(-q+fee)/n]); continue
        remaining=-n; cost=Decimal(0); unknown_cost=False
        while remaining>0 and lots[m]:
            lot=lots[m][0]; used=min(remaining,lot[0]); remaining-=used; lot[0]-=used; 
            if lot[1] is None: unknown_cost=True
            else: cost+=used*lot[1]
            if not lot[0]: lots[m].popleft()
        if remaining or unknown_cost or cost<=0: bad.add(m); reasons['missing_purchase_cost'].add(m); continue
        totals[m][0]+=cost; totals[m][1]+=q-fee; sale_count[m]+=1
    rows=[(c,r) for m,(c,r) in totals.items() if m not in bad and c>0]
    count=len(rows); cost=sum((c for c,r in rows),Decimal(0)); pnl=sum((r-c for c,r in rows),Decimal(0)); wins=sum(r>c for c,r in rows); losses=sum(r<c for c,r in rows)
    return {'diagnostic_matched_sales':sum(sale_count.values()),'diagnostic_excluded_matched_sales':sum(sale_count[m] for m in bad),'profit_fallback_swaps':fallback_swaps,'profit_scope':'explicit SOL swaps or corroborated native/wrapped SOL swaps (estimated fallback); FIFO realized portions; network fee only; sample not lifetime', 'profit_status':'partial' if bad or ambiguous_swaps or fallback_swaps or len(sold)!=count else ('sample_only' if count else 'insufficient'), 'profit_tokens':count,'profit_exclusion_reasons':{k:len(v) for k,v in reasons.items()},'profit_mint_audit':[{'mint':m,'sold':m in sold,'reasons':sorted(k for k,v in reasons.items() if m in v),'matched_sales':sale_count[m]} for m in sorted(bad)],'profit_excluded_sold_tokens':len(bad & sold),'profit_excluded_tokens':len(bad),'profit_ambiguous_swaps':ambiguous_swaps,'profit_coverage_pct':100*count/len(sold) if sold else None,'profit_win_rate':100*wins/count if count else None,'profit_pnl_sol':float(pnl) if count else None,'profit_roi_pct':float(100*pnl/cost) if cost else None,'profit_winning_tokens':wins if count else None,'profit_loss_pct':100*losses/count if count else None,'profit_deep_loss_pct':100*sum(r<c/2 for c,r in rows)/count if count else None}


@app.route('/api/helius/compare-s',methods=['GET','POST'])
def compare_s():
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>V64S offline FIFO comparison</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run comparison</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    from collections import Counter
    old=Counter(); new=Counter(); wallets=errors=0
    with contextlib.closing(sqlite3.connect(DB_PATH)) as db:
        db.execute('PRAGMA query_only=ON')
        for addr,raw in db.execute('SELECT addr,txs FROM raw_samples'):
            try:
                txs=json.loads(raw); a=profit_sample_quote(addr,txs); z=profit_sample_quote_s(addr,txs)
                wallets+=1
                for r,c in ((a,old),(z,new)):
                    c['wallets_with_rate']+=r['profit_win_rate'] is not None
                    c['profit_tokens']+=r['profit_tokens']
                    c['excluded_matched_sales']+=sum(m['matched_sales'] for m in r['profit_mint_audit'])
                    c['missing_purchase_cost']+=r['profit_exclusion_reasons'].get('missing_purchase_cost',0)
            except (ValueError,TypeError,KeyError,AttributeError,ArithmeticError): errors+=1
    return {'version':'V64S','wallets':wallets,'old':dict(old),'experimental':dict(new),'sample_errors':errors,'read_only':True,'helius_requests':0,'warning':'SOL only; conservative exclusions unchanged; no production qualification changes.'}

def coverage_t(addr, txs):
    from collections import Counter
    valid=[t for t in txs if isinstance(t,dict) and isinstance(t.get('timestamp'),(int,float)) and not t.get('transactionError')]
    times=[t['timestamp'] for t in valid]
    r=profit_sample_quote_s(addr,valid)
    types=Counter(t.get('type') or 'UNKNOWN' for t in valid)
    return {'wallet':addr,'transactions':len(txs),'valid':len(valid),'span_seconds':max(times)-min(times) if times else None,'oldest':min(times) if times else None,'newest':max(times) if times else None,'swap_count':types['SWAP'],'unknown_count':types['UNKNOWN'],'missing_purchase_cost':r['profit_exclusion_reasons'].get('missing_purchase_cost',0),'profit_tokens':r['profit_tokens'],'excluded_matched_sales':r['diagnostic_excluded_matched_sales'],'profit_coverage_pct':r['profit_coverage_pct']}

@app.route('/api/helius/coverage-t',methods=['GET','POST'])
def audit_t():
    if request.method=='GET':
        return Response('<meta name="viewport" content="width=device-width,initial-scale=1"><h3>V64T offline coverage audit</h3><form method="post"><input type="password" name="token" placeholder="Storage token" required><button>Run audit</button></form>',mimetype='text/html',headers={'Cache-Control':'no-store'})
    secret=os.environ.get('SOLSCOPE_STORAGE_TOKEN','')
    if not secret or not hmac.compare_digest(request.form.get('token',''),secret): return {'error':'Storage token required'},403
    rows=[]; errors=0
    with contextlib.closing(sqlite3.connect(DB_PATH)) as db:
        db.execute('PRAGMA query_only=ON')
        for addr,raw in db.execute('SELECT addr,txs FROM raw_samples'):
            try: rows.append(coverage_t(addr,json.loads(raw)))
            except (ValueError,TypeError,KeyError,AttributeError,ArithmeticError): errors+=1
    ranked=sorted((r for r in rows if r['missing_purchase_cost'] and r['swap_count']),key=lambda r:(-r['excluded_matched_sales'],-r['missing_purchase_cost'],r['wallet']))
    return {'version':'V64T','read_only':True,'helius_requests':0,'wallets':len(rows),'sample_errors':errors,'span_under_day':sum(r['span_seconds'] is not None and r['span_seconds']<86400 for r in rows),'missing_purchase_wallets':sum(bool(r['missing_purchase_cost']) for r in rows),'review_candidates':ranked[:5],'rows':rows,'warning':'Review priority only; missing cost can reflect transfers or unsupported swaps, not necessarily missing history. No qualification changes.'}

threading.Thread(target=auto_loop64,daemon=True,name='solscope-discovery').start()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
