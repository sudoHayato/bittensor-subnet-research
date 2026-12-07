import bittensor as bt, json, sys
f=lambda b: float(b.tao) if hasattr(b,'tao') else float(b)
s=bt.Subtensor(network='wss://archive.chain.opentensor.ai:443')
cur=s.block
offs={'now':0,'m3d':21600,'m7d':50400,'m14d':100800}
which=sys.argv[1:] or list(offs)
for k in which:
    b=cur-offs[k]
    try:
        m=s.get_all_metagraphs_info(block=b)
    except Exception as e:
        print(k,'ERR',repr(e)[:300]); continue
    out={}
    for x in m:
        if x.netuid==0: continue
        out[x.netuid]=dict(block=x.block,tempo=x.tempo,imm=x.immunity_period,price=f(x.moving_price),
          hk=list(x.hotkeys),ck=list(x.coldkeys),reg=list(x.block_at_registration),
          em=[f(e) for e in x.emission],inc=list(x.incentives),vp=list(x.validator_permit))
    json.dump(dict(block=b,subnets=out),open(f'snap_{k}_2026-12-06.json','w'))
    print(k,b,len(out),flush=True)
