"""Optional: rebuild the one-page figure after running analysis.R."""
import matplotlib.pyplot as plt
import csv
with open('results/wealth_usd.csv') as f: rows=list(csv.DictReader(f))
navy,green,gray='#142F48','#007666','#536579'
fig=plt.figure(figsize=(10,10),facecolor='#FAFAF7')
def label(x,y,s,size=12,c=navy,b='normal'):
    fig.text(x,y,s,fontsize=size,color=c,weight=b,parse_math=False)
label(.08,.94,'INVESTMENT RESEARCH     /     01                                      USD    •    2022–2025',11,green,'bold')
label(.08,.875,'What drove the portfolio’s lead?',29,navy,'bold')
label(.08,.825,'A $500,000 portfolio with 50% stocks, 30% bonds, 10% gold and 10% cash\nversus a 60% stock and 40% bond benchmark. Both rebalance annually.',13)
ax=fig.add_axes([.145,.455,.68,.29],facecolor='none')
for key,col,title,offset in [('proposed',green,'Portfolio',11),('benchmark',navy,'60/40',0),('gold_to_cash',gray,'Gold → cash',-15)]:
    v=[500]+[float(row[key])/1000 for row in rows]
    ax.plot(range(2021,2026),v,marker='o',color=col,lw=2.6,ls='--' if offset<0 else '-')
    ax.text(2025.12,v[-1]+offset,title+'\n$'+format(v[-1]*1000,',.0f'),color=col,va='center',weight='bold')
ax.set(xticks=range(2021,2026),xticklabels=['Start','2022','2023','2024','2025'],xlim=(2020.92,2025.05),ylim=(395,715))
ax.spines[:].set_visible(False)
ax.grid(axis='y',alpha=.3)
ax.tick_params(length=0,pad=9,colors=gray)
label(.08,.77,'YEAR-END VALUE   /   USD THOUSANDS',10,gray,'bold')
label(.08,.35,'01    The lead began in a falling market',16,green,'bold')
label(.08,.29,'In 2022 the portfolio lost 13.05% versus 16.10% for the benchmark. The smaller\nloss preserved $15,250. By year-end 2024 the lead had narrowed to $11,504.')
label(.08,.22,'02    Gold changed the outcome',16,green,'bold')
label(.08,.16,'Gold returned 64.6% in 2025. Moving its entire weight to zero-yield cash for all four\nyears would have turned a $36,176 lead into a $23,137 shortfall.')
label(.08,.075,'BlackRock iShares annual USD returns (IVV, AGG, IAU), rounded to 0.1 percentage point. Simulated, before\ntaxes and trading costs. Four annual observations cannot establish a persistent advantage.',10,gray)
label(.08,.025,'MARIA CAMILA FERNÁNDEZ GIRALDO    /    PORTFOLIO STUDY',9,navy,'bold')
fig.savefig('figures/Portfolio.png',dpi=160)
