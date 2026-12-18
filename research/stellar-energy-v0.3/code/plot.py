from pathlib import Path
import csv
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'results'/name).open() as f:return list(csv.DictReader(f))
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':160})
fig,ax=plt.subplots(2,1,figsize=(8,7),layout='constrained')
for name,col in zip(['conservative','middle','optimistic'],['#28678a','#cc7934','#4c8b67']):
    r=read(name+'_annual.csv')
    years=[int(x['year']) for x in r]
    ax[0].plot(years,[max(float(x['end_P_W']),1e8) for x in r],label=name,color=col,lw=2)
    ax[1].plot(years,[float(x['cumulative_virgin_kg'])/3.301e22 for x in r],color=col,lw=2)
ax[0].set_yscale('log');ax[0].set_ylim(1e8,2e26)
for y,l in [(1e24,'1e24 W'),(1.1484e26,'100% capture, 30% net')]:
    ax[0].axhline(y,color='#555555',ls=':',lw=1);ax[0].text(2040,y*1.1,l,fontsize=9)
for a in ax:
    a.axvline(3600,color='#444444',ls='--',lw=1);a.grid(alpha=.17);a.set_xlim(2026,5000)
ax[0].set_ylabel('End-of-year solar output (W)');ax[0].legend(loc='lower right')
ax[1].set_ylabel('Cumulative virgin resource / budget');ax[1].set_xlabel('Year CE');ax[1].set_ylim(-.03,1.08)
ax[1].axhline(1,color='#555555',ls=':',lw=1)
fig.savefig(root/'results'/'capacity_paths.png',bbox_inches='tight')
