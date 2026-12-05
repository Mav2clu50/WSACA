import numpy as np, pandas as pd
def make(seed=1,n=2000,nb=25,nlt=8,s=0.15,lt_eff=None,lt_share=0.3,lt_nbrs=4,plat_eff=None,plat_sizes=None,split_lt=False,overlap=False,trend=0.0,regress=0.0,levels=None,year=2025,nplats=150,days=365):
    r=np.random.default_rng(seed)
    nbrs=[f'N{100+i}' for i in range(nb)]
    lv=dict(zip(nbrs, levels if levels is not None else r.uniform(0.86,0.98,nb)))
    medp=dict(zip(nbrs,r.uniform(280e3,900e3,nb)))
    rows=[]
    nbr=r.choice(nbrs,n)
    # default land table: each nbhd draws from 2 "home" tables so tables span nbhds
    home={k:r.choice([f'LT{j:02d}' for j in range(1,nlt+1)],2,replace=False) for k in nbrs}
    lt=np.array([r.choice(home[k]) for k in nbr],dtype=object)
    plat=np.array(['']*n,dtype=object)
    # plats nested in nbhd
    pid=0
    sizes=r.integers(2,16,nplats)
    idx_by={k:list(np.where(nbr==k)[0]) for k in nbrs}
    for sz in sizes:
        k=r.choice(nbrs); pool=[i for i in idx_by[k] if plat[i]=='']
        if len(pool)<sz: continue
        pid+=1
        for i in r.choice(pool,sz,replace=False): plat[i]=f'PL{pid:04d}'
    mult=np.ones(n); truth={}
    if lt_eff:
        tn=list(r.choice(nbrs,lt_nbrs,replace=False))
        for k in tn:
            ii=np.array(idx_by[k]); pick=r.choice(ii,int(round(lt_share*len(ii))),replace=False)
            lt[pick]='LT_PLANT'
            if split_lt and k!=tn[0]: continue
            mult[pick]*=lt_eff
        truth['lt']={'code':'LT_PLANT','mult':lt_eff,'nbrs':tn,'n':int((lt=='LT_PLANT').sum()),'split':split_lt}
    if plat_eff:
        truth['plats']={}
        for sz in plat_sizes:
            k=r.choice(nbrs) if not overlap else truth['lt']['nbrs'][0]
            pool=[i for i in idx_by[k] if plat[i]=='' and (not overlap or lt[i]=='LT_PLANT')]
            if len(pool)<sz: continue
            pid+=1; code=f'PLANT{pid:04d}'
            for i in r.choice(pool,sz,replace=False): plat[i]=code; mult[i]*=plat_eff
            truth['plats'][code]=sz
    d0=pd.Timestamp(f'{year}-01-01'); day=r.integers(0,days,n); date=d0+pd.to_timedelta(day,'D')
    price=np.array([medp[k] for k in nbr])*np.exp(r.normal(0,0.35,n))
    price*=np.exp(trend*day/365)     # market appreciation through the year
    base=np.array([lv[k] for k in nbr])*mult*np.exp(r.normal(0,s,n))
    base*= (price/np.median(price))**(-regress)
    av=base*price/np.exp(trend*day/365)   # AV frozen at Jan 1 level
    share=np.clip(r.normal(0.35,0.10,n),0.08,0.85)
    df=pd.DataFrame({'Parcel Number':[f'P{100000+i}' for i in range(n)],'Sale Date':date.strftime('%m/%d/%Y'),'Sale Price':np.round(price,-2).astype(int),
       'Total AV':np.round(av,-2).astype(int)})
    df['Land AV']=np.round(df['Total AV']*share,-2).astype(int); df['Imp AV']=df['Total AV']-df['Land AV']
    df['Neighborhood']=nbr; df['Land Table']=lt; df['Plat']=plat
    df['Year Built']=r.integers(1950,2024,n); df['Living Area']=r.integers(800,3600,n); df['Acres']=np.round(r.lognormal(-1.2,0.8,n),2)
    return df,truth
