"""Cloudflare Web Analytics のアクセス数を表示する（Claude の作業環境用）。
認証キーは作業環境の Network secrets（api.cloudflare.com）から自動で付く。キーはここに書かない。
使い方: python3 scripts/analytics.py [日数（既定7）] [ホスト名（例 qsuke33.com。省略で全サイト合計）]
"""
import json,urllib.request,datetime,sys
ACC="8b19b467294c18b11eb0f49049925887"
now=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None); since=(now-datetime.timedelta(days=int(sys.argv[1]) if len(sys.argv)>1 else 7)).strftime('%Y-%m-%dT%H:%M:%SZ'); until=now.strftime('%Y-%m-%dT%H:%M:%SZ')
HOST=sys.argv[2] if len(sys.argv)>2 else None
q='''query($a:String!,$j:AccountRumPageloadEventsAdaptiveGroupsFilter_InputObject,$f:AccountRumPageloadEventsAdaptiveGroupsFilter_InputObject){viewer{accounts(filter:{accountTag:$a}){
 total: rumPageloadEventsAdaptiveGroups(limit:1, filter:$f){ count sum{visits} }
 pages: rumPageloadEventsAdaptiveGroups(limit:30, filter:$f, orderBy:[count_DESC]){ count sum{visits} dimensions{ requestPath } }
 refs: rumPageloadEventsAdaptiveGroups(limit:200, filter:$f, orderBy:[count_DESC]){ count dimensions{ refererHost } }
 ctry: rumPageloadEventsAdaptiveGroups(limit:8, filter:$f, orderBy:[count_DESC]){ count sum{visits} dimensions{ countryName } }
 jppages: rumPageloadEventsAdaptiveGroups(limit:30, filter:$j, orderBy:[count_DESC]){ count dimensions{ requestPath } }
 jprefs: rumPageloadEventsAdaptiveGroups(limit:200, filter:$j, orderBy:[count_DESC]){ count dimensions{ refererHost } }
 devs: rumPageloadEventsAdaptiveGroups(limit:5, filter:$f, orderBy:[count_DESC]){ count dimensions{ deviceType } }
}}}'''
# AI の回答のリンクから来たとわかる参照元（2026-12-26 追加。新しいAIが参照元に出たらここに足す）。
# Google の「AIによる概要」・AIモードは google.com としか出ないので分けられない。参照元が消えて「直接」に混ざるAIもある。
AI=[('Meta AI',('meta.ai',)),('ChatGPT',('chatgpt.com','chat.openai.com')),('Copilot',('copilot.microsoft.com','copilot.cloud.microsoft','copilot.com')),('Perplexity',('perplexity.ai',)),
    ('Gemini',('gemini.google.com','bard.google.com')),('Claude',('claude.ai',)),('Grok',('grok.com',)),('Felo',('felo.ai',)),('Genspark',('genspark.ai',)),('DeepSeek',('deepseek.com',))]
def ai_line(refs):
    n={}
    for x in refs:
        h=(x['dimensions']['refererHost'] or '').lower()
        for name,hosts in AI:
            if any(h==d or h.endswith('.'+d) for d in hosts): n[name]=n.get(name,0)+x['count']
    return 'PV %d（%s）'%(sum(n.values()),'・'.join('%s %d'%i for i in sorted(n.items(),key=lambda i:-i[1])) or '参照元に出たAIなし')
F=dict({"datetime_geq":since,"datetime_leq":until},**({"requestHost":HOST} if HOST else {}))
req=urllib.request.Request("https://api.cloudflare.com/client/v4/graphql",data=json.dumps({"query":q,"variables":{"a":ACC,"f":F,"j":dict(F,countryName="JP")}}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(req,timeout=30))
if d.get('errors'): print(d['errors']); sys.exit()
a=d['data']['viewer']['accounts'][0]
t=a['total'][0] if a['total'] else {'count':0,'sum':{'visits':0}}
print('期間',since,'〜',until,HOST or '全サイト'); print('PV',t['count'],'訪問',t['sum']['visits'])
jp=next((x for x in a['ctry'] if x['dimensions']['countryName']=='JP'),{'count':0,'sum':{'visits':0}})
print('★日本から（人の訪問の目安。海外は巡回ボットが多い） PV',jp['count'],'訪問',jp['sum']['visits'])
print('★AIから（日本） '+ai_line(a['jprefs'])); print('　AIから（全体） '+ai_line(a['refs']))
print('-- 日本からのページ'); [print(x['count'],x['dimensions']['requestPath']) for x in a['jppages']]
print('-- 日本からの参照元'); [print(x['count'],x['dimensions']['refererHost'] or '(直接)') for x in a['jprefs'][:15]]
print('-- 国'); [print(x['count'],x['dimensions']['countryName']) for x in a['ctry']]
print('-- 全体のページ'); [print(x['count'],x['dimensions']['requestPath']) for x in a['pages']]
print('-- 全体の参照元'); [print(x['count'],x['dimensions']['refererHost'] or '(直接)') for x in a['refs'][:15]]
print('-- 端末'); [print(x['count'],x['dimensions']['deviceType']) for x in a['devs']]
