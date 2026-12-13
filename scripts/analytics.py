"""Cloudflare Web Analytics のアクセス数を表示する（Claude の作業環境用）。
認証キーは作業環境の Network secrets（api.cloudflare.com）から自動で付く。キーはここに書かない。
使い方: python3 scripts/analytics.py [日数（既定7）] [ホスト名（例 qsuke33.com。省略で全サイト合計）]
"""
import json,urllib.request,datetime,sys
ACC="8b19b467294c18b11eb0f49049925887"
now=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None); since=(now-datetime.timedelta(days=int(sys.argv[1]) if len(sys.argv)>1 else 7)).strftime('%Y-%m-%dT%H:%M:%SZ'); until=now.strftime('%Y-%m-%dT%H:%M:%SZ')
HOST=sys.argv[2] if len(sys.argv)>2 else None
q='''query($a:String!,$f:AccountRumPageloadEventsAdaptiveGroupsFilter_InputObject){viewer{accounts(filter:{accountTag:$a}){
 total: rumPageloadEventsAdaptiveGroups(limit:1, filter:$f){ count sum{visits} }
 pages: rumPageloadEventsAdaptiveGroups(limit:30, filter:$f, orderBy:[count_DESC]){ count sum{visits} dimensions{ requestPath } }
 refs: rumPageloadEventsAdaptiveGroups(limit:15, filter:$f, orderBy:[count_DESC]){ count dimensions{ refererHost } }
 devs: rumPageloadEventsAdaptiveGroups(limit:5, filter:$f, orderBy:[count_DESC]){ count dimensions{ deviceType } }
}}}'''
req=urllib.request.Request("https://api.cloudflare.com/client/v4/graphql",data=json.dumps({"query":q,"variables":{"a":ACC,"f":dict({"datetime_geq":since,"datetime_leq":until},**({"requestHost":HOST} if HOST else {}))}}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(req,timeout=30))
if d.get('errors'): print(d['errors']); sys.exit()
a=d['data']['viewer']['accounts'][0]
t=a['total'][0] if a['total'] else {'count':0,'sum':{'visits':0}}
print('期間',since,'〜',until,HOST or '全サイト'); print('PV',t['count'],'訪問',t['sum']['visits'])
print('-- ページ'); [print(x['count'],x['dimensions']['requestPath']) for x in a['pages']]
print('-- 参照元'); [print(x['count'],x['dimensions']['refererHost'] or '(直接)') for x in a['refs']]
print('-- 端末'); [print(x['count'],x['dimensions']['deviceType']) for x in a['devs']]
