import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
greg=[1 if (y%4==0 and (y%100!=0 or y%400==0)) else 0 for y in range(400)]
stur=[(n+1)*97//400 - n*97//400 for n in range(400)]
def drift(p):
    m=sum(p)/len(p); D=0; out=[0]
    for x in p: D+=x-m; out.append(D)
    return out
fig,ax=plt.subplots(3,1,figsize=(10,6.5),gridspec_kw={'height_ratios':[3,0.5,0.5]})
dg,ds=drift(greg),drift(stur)
ax[0].plot(range(401),[d-min(dg) for d in dg],color='#b5523b',lw=1.2,label=f'Gregorian rule: wanders {max(dg)-min(dg):.2f} days')
ax[0].plot(range(401),[d-min(ds) for d in ds],color='#2f6f8f',lw=1.2,label=f'Balanced rule, same 97 leaps: {max(ds)-min(ds):.2f} days')
ax[0].set_ylim(-0.1,2.9); ax[0].set_ylabel('calendar ahead of its own\naverage year (days)'); ax[0].legend(loc='upper left',fontsize=9,frameon=False)
ax[0].set_title('Same 97 leap days in 400 years, placed two ways',fontsize=12)
for a,p,c,t in [(ax[1],greg,'#b5523b','Gregorian leap years'),(ax[2],stur,'#2f6f8f','Balanced leap years  (400/97 = 4 + 1/(8 + 1/12))')]:
    a.bar(range(400),p,width=1.0,color=c); a.set_yticks([]); a.set_xlim(0,400); a.set_ylabel(t,rotation=0,ha='left',va='center',fontsize=8,labelpad=0); a.yaxis.set_label_coords(0.005,1.35)
ax[2].set_xlabel('year within the 400-year cycle')
for a in ax[:2]: a.set_xlim(0,400)
ax[1].set_xticks([])
plt.tight_layout(); plt.savefig('leapcode_card.png',dpi=110)
