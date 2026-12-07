import json, statistics, collections
TAO_EUR=145.72; BL=7200
S={k:json.load(open(f'snap_{k}_2026-12-06.json'))['subnets'] for k in ['now','m3d','m7d','m14d']}
out={}
for n,now in S['now'].items():
    old=S['m14d'].get(n); m7=S['m7d'].get(n)
    if not old or not m7: continue
    tpd=7200/(now['tempo']+1); blk=now['block']
    N=len(now['hk']); vp=now['vp']
    miners=[i for i in range(N) if not vp[i]]
    ems=[now['em'][i] for i in miners]; tot=sum(ems)
    earn=[e for e in ems if e>0]; medE=statistics.median(earn) if earn else 0
    old_ck=set(old['ck'])
    # genuine-new coldkeys now: not in m14d snapshot
    byck=collections.defaultdict(list)
    for i in miners: byck[now['ck'][i]].append(i)
    new_ck=[c for c in byck if c not in old_ck]
    new_uids=[i for c in new_ck for i in byck[c]]
    new_em=sum(now['em'][i] for i in new_uids)
    rotating=[i for i in miners if blk-now['reg'][i]<14*BL and now['ck'][i] in old_ck]  # fresh hotkey from known coldkey
    rot_em=sum(now['em'][i] for i in rotating)
    # cohort: coldkeys new at m7d (present at m7d, absent at m14d), miners only at m7d
    vp7=m7['vp']; N7=len(m7['hk'])
    c7=collections.defaultdict(list)
    for i in range(N7):
        if not vp7[i]: c7[m7['ck'][i]].append(i)
    cohort=[c for c in c7 if c not in old_ck]
    nowck=set(now['ck'])
    surv=0; earnnow=0; ge=0; earn_then=0
    for c in cohort:
        if sum(m7['em'][i] for i in c7[c])>0: earn_then+=1
        if c in nowck:
            surv+=1
            u=byck.get(c,[]); e=sum(now["em"][i] for i in u)
            if e>0: earnnow+=1
            if medE>0 and u and e/len(u)>=medE: ge+=1
    # per-uid eur/day for new coldkeys (those with 1 uid)
    single=[now['em'][byck[c][0]] for c in new_ck if len(byck[c])==1]
    out[n]=dict(new_ck_now=len(new_ck),new_ck_uids=len(new_uids),new_ck_emission_share=(new_em/tot if tot>0 else None),
      new_ck_earning_share=(sum(1 for i in new_uids if now['em'][i]>0)/len(new_uids) if new_uids else None),
      new_ck_median_eur_day_per_uid=(statistics.median([now['em'][i] for i in new_uids])*tpd*now['price']*TAO_EUR if new_uids else None),
      rotating_hotkeys_from_known_ck=len(rotating),rotating_emission_share=(rot_em/tot if tot>0 else None),
      cohort7_new_ck=len(cohort),cohort7_survived=(surv/len(cohort) if cohort else None),cohort7_earning_then=(earn_then/len(cohort) if cohort else None),
      cohort7_earning_now=(earnnow/len(cohort) if cohort else None),cohort7_reached_median=(ge/len(cohort) if cohort else None))
json.dump(out,open('newcomer_coldkey_metrics_2026-12-06.json','w'),indent=1)
names={m['netuid']:m['subnet_name'] for m in json.load(open('taostats_subnet_meta_2026-12-06.json'))}
nm=json.load(open('newcomer_metrics_2026-12-06.json'))
f=lambda x,p=2:'-' if x is None else f"{x:.{p}f}"
print("net name pool | newCK n uids emShare earn% med€/d/uid | rotatingHK n emShare | cohort7(newCK@-7d): n surv earnThen earnNow reachMed")
for n in ['13','79','24','50','7','62','5','28','101','83','22','33','67','32','31','92','132','105','54','45','51','107','19','58','117','41','61','80','120','8','44']:
    r=out.get(n); 
    if not r: print(n,'nodata'); continue
    print(n,names[int(n)][:12],f(nm[n]['pool_tao_day'],1),'|',r['new_ck_now'],r['new_ck_uids'],f(r['new_ck_emission_share']),f(r['new_ck_earning_share']),f(r['new_ck_median_eur_day_per_uid']),'|',r['rotating_hotkeys_from_known_ck'],f(r['rotating_emission_share']),'|',r['cohort7_new_ck'],f(r['cohort7_survived']),f(r['cohort7_earning_then']),f(r['cohort7_earning_now']),f(r['cohort7_reached_median']))
