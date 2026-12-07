import bittensor as bt, json, statistics, datetime
TAO_EUR=145.72
s=bt.Subtensor(network='finney')
m=s.get_all_metagraphs_info()
f=lambda b: float(b.tao) if hasattr(b,'tao') else float(b)
out={}
for x in m:
    n=x.netuid
    if n==0: continue
    N=x.num_uids
    em=[f(e) for e in x.emission]; inc=list(x.incentives); vp=list(x.validator_permit)
    reg=list(x.block_at_registration); blk=x.block
    tempo=x.tempo; tpd=7200/(tempo+1)
    price=f(x.moving_price)
    miners=[i for i in range(N) if not vp[i]]
    memis=sorted([em[i] for i in miners],reverse=True)
    earning=[e for e in memis if e>0]
    imm=[i for i in miners if blk-reg[i] < x.immunity_period]
    tot=sum(memis)
    def share(k): return sum(memis[:k])/tot if tot>0 else None
    med=statistics.median(memis) if memis else 0
    # new miner estimate: median of earning miners
    medE=statistics.median(earning) if earning else 0
    out[n]=dict(netuid=n,name=x.name,block=blk,tempo=tempo,num_uids=N,max_uids=x.max_uids,validators=sum(vp),miners=len(miners),
      miners_earning=len(earning),immune_miners=len(imm),immunity_period=x.immunity_period,
      burn_tao=f(x.burn),burn_eur=f(x.burn)*TAO_EUR,min_burn=f(x.min_burn),max_burn=f(x.max_burn),registration_allowed=x.registration_allowed,
      target_regs_per_interval=x.target_regs_per_interval,
      price_tao=price,alpha_emitted_per_tempo_miners=tot,tempos_per_day=tpd,
      miner_pool_alpha_day=tot*tpd,miner_pool_tao_day=tot*tpd*price,
      top1_share=share(1),top10_share=share(10),top10pct_share=share(max(1,len(miners)//10)),
      median_miner_alpha_day=med*tpd,median_earning_miner_alpha_day=medE*tpd,
      median_earning_miner_tao_day=medE*tpd*price,median_earning_miner_eur_day=medE*tpd*price*TAO_EUR,
      mean_miner_eur_day=(tot/len(miners)*tpd*price*TAO_EUR if miners else 0),
      bottom_decile_earning_eur_day=(sorted(earning)[len(earning)//10]*tpd*price*TAO_EUR if earning else 0),
      validator_stake_top1_share=None, tao_in_emission=f(x.tao_in_emission), alpha_out_emission=f(x.alpha_out_emission),
      regs_last_immunity=len(imm))
    # validator concentration by stake of permit holders
    st=[f(x.total_stake[i]) for i in range(N) if vp[i]]
    if st and sum(st)>0: out[n]['validator_stake_top1_share']=max(st)/sum(st)
ts=datetime.datetime.now().isoformat()
json.dump(dict(collected_at=ts,block=m[0].block,tao_eur=TAO_EUR,subnets=out),open('chain_metagraph_2026-12-06.json','w'),indent=1)
print(len(out),ts)
