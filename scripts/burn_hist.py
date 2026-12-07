import bittensor as bt, json, sys
nets=[int(x) for x in sys.argv[1].split(',')]
res={}
for ep in ['wss://archive.chain.opentensor.ai:443','finney']:
    try:
        s=bt.Subtensor(network=ep)
        cur=s.block
        offs={'now':0,'-1d':7200,'-3d':21600,'-7d':50400,'-14d':100800}
        ok=True
        for n in nets:
            res[n]={}
            for k,o in offs.items():
                b=cur-o
                h=s.substrate.get_block_hash(b)
                v=s.substrate.query('SubtensorModule','Burn',[n],block_hash=h)
                res[n][k]=int(v.value if hasattr(v,'value') else v)/1e9
            print(n,res[n],flush=True)
        print('endpoint',ep,'block',cur); break
    except Exception as e:
        print('ERR',ep,repr(e)[:300]); res={}
json.dump(res,open('burn_history_2026-12-06.json','w'),indent=1)
