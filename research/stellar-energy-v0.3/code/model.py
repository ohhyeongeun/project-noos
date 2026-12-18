"""Conditional stock-flow analysis. SI units, money in illustrative 2025 USD-equivalent.
No empirical calibration for future parameters. Python standard library only.
"""
from dataclasses import dataclass, asdict, replace
import csv, math, json
from pathlib import Path

C=299792458.; L=3.828e26; AU=149597870700.; SIGMA=5.670374419e-8
YEAR=365.25*86400; P0=3.2e12; Y0=1.18e14; M0=1.066e14
MERCURY=3.301e23; ETA=.30; EMISSIVITY=.9; T=600.
F=L/(4*math.pi*AU**2); FLUX=EMISSIVITY*SIGMA*T**4
# Total captured energy -> ultimate heat; independent radiator and collector mass
COLLECTOR_KG_M2=5.; RADIATOR_KG_M2=1.
MU=COLLECTOR_KG_M2/(ETA*F)+RADIATOR_KG_M2/(ETA*FLUX)
DT=17.6e6*1.602176634e-19/(5.030151*1.66053906660e-27)
# D+T neutral atom masses approximate; energy includes neutrons

def mass_fuel(p, eta, density=C*C):
    return p*YEAR/(eta*density)

def cagr(base,target,n): return math.expm1(math.log(target/base)/n)

def static(p):
    # solely solar output; no external energy sources in this illustrative sizing
    area=p/(ETA*F); rad=p/(ETA*FLUX)
    mass=MU*p
    return dict(P_W=p,solar_fraction=p/(ETA*L),collector_m2=area,radiator_m2=rad,
        installed_kg=mass,mercury_fraction=mass/MERCURY,
        current_extraction_years=mass/M0,construction_J=mass*1e8,
        stock_USD_equiv=p,stock_vs_world_K=p/(3*Y0),
        average_new_capital_share_current_GDP=p/(1500*Y0),
        minimum_annual_maintenance_share_current_GDP=.01*p/Y0,
        power_CAGR_to_3600=cagr(P0,p,1574),
        energy_J_per_year=p*YEAR,
        digital_energy_only_100W=.1*p/100,digital_energy_only_1kW=.1*p/1000,
        digital_energy_only_10kW=.1*p/10000)

@dataclass(frozen=True)
class Scenario:
    name:str
    g:float # exogenous real output growth envelope
    share:float # fraction of GDP available to project
    price:float # USD-equivalent per installed W (includes replacement)
    throughput_growth:float
    seed_throughput:float=1e8 # kg/year from space industry in 2100, assumed
    start:int=2100
    depreciation:float=.01
    recycle:float=.95
    construction_J_kg:float=1e8
    build_energy_share:float=.15
    resource_kg:float=.1*MERCURY
    mu:float=MU
    gift_year:int=3600 # external source, not counted as solar or in virgin material ledger
    gift_W:float=0.

SCENARIOS=[Scenario("conservative",.01,.01,3.,.012),
           Scenario("middle",.02,.03,1.,.025),
           Scenario("optimistic",.03,.08,.1,.04)]
TARGETS=[1e16,1e20,1e24,.01*ETA*L,.1*ETA*L,ETA*L]

def run(s,end=5000):
    p=0.; cum_virgin=0.; cum_build=0.; cum_invest=0.; cum_output=0.; k=3*Y0
    rows=[]; reached={}
    for year in range(2026,end+1):
        y=Y0*(1+s.g)**(year-2026)
        # beginning-of-year state and GDP; 25% total gross investment including energy project
        retired=p*s.depreciation; survived=p-retired
        gift=s.gift_W if year>=s.gift_year else 0.
        if year<s.start:
            additions=0.; limiting="pre-seed"; virgin=0.; spending=0.; build=0.
            survived=p # no asset
        else:
            throughput=s.seed_throughput*(1+s.throughput_growth)**(year-s.start)
            recovered=s.recycle*retired*s.mu
            caps={
                "capital":s.share*y/s.price,
                "industry":throughput/s.mu,
                "build_energy":s.build_energy_share*(P0+p+gift)*YEAR/(s.construction_J_kg*s.mu),
                "virgin_material":(max(0.,s.resource_kg-cum_virgin)+recovered)/s.mu,
                "stellar_flux":max(0.,ETA*L-survived)}
            limiting=min(caps,key=caps.get); additions=max(0.,caps[limiting])
            virgin=max(0.,additions*s.mu-recovered)
            spending=additions*s.price; build=additions*s.mu*s.construction_J_kg
            assert spending <= s.share*y*(1+1e-10)
            assert build <= s.build_energy_share*(P0+p+gift)*YEAR*(1+1e-10)
            assert cum_virgin+virgin<=s.resource_kg*(1+1e-10)
        # count full-year generation at opening stock (no instantaneous new production)
        cum_output += p*YEAR
        p=survived+additions
        cum_virgin+=virgin; cum_build+=build; cum_invest+=spending
        k=.96*k+.25*y # accounting envelope, includes spending; not a production function
        assert p<=ETA*L*(1+1e-10)
        assert p*s.mu<=cum_virgin*(1+1e-9)+1e-6 # mass conservation
        row=dict(year=year,end_P_W=p,external_gift_W=gift,real_GDP_equiv=y,aggregate_K_end_equiv=k,
                 project_K_end_equiv=p*s.price,additions_W=additions,
                 capex_equiv=spending,capex_share=spending/y,virgin_kg=virgin,
                 cumulative_virgin_kg=cum_virgin,cumulative_build_J=cum_build,
                 cumulative_capex_equiv=cum_invest,cumulative_solar_J=cum_output,
                 build_J=build,installed_kg=p*s.mu,bottleneck=limiting,
                 energy_only_minds_1kW=.1*p/1000)
        rows.append(row)
        for target in TARGETS:
            if p>=target and target not in reached: reached[target]=year
    return rows,reached

def write_csv(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    root=Path(__file__).resolve().parents[1]; out=root/'results';out.mkdir(exist_ok=True)
    write_csv(out/'static_targets.csv',[static(p) for p in TARGETS])
    summary=[]; milestones=[]; sens=[]
    for s in SCENARIOS:
        rows,reached=run(s)
        write_csv(out/f'{s.name}_annual.csv',rows)
        row=rows[3600-2026]; peak=max(rows,key=lambda x:x['end_P_W'])
        summary.append(dict(scenario=s.name,**row,peak_until_5000_W=peak['end_P_W'],peak_year=peak['year']))
        milestones.append(dict(scenario=s.name,**{f'{p:.3e}_W':reached.get(p,'not by 5000') for p in TARGETS}))
    for variant in [SCENARIOS[1],replace(SCENARIOS[1],name='late_seed_2300',start=2300),
        replace(SCENARIOS[1],name='industry_1.5pct',throughput_growth=.015),
        replace(SCENARIOS[1],name='industry_3.5pct',throughput_growth=.035),
        replace(SCENARIOS[1],name='GDP_1pct',g=.01),
        replace(SCENARIOS[1],name='allocation_1pct',share=.01),
        replace(SCENARIOS[1],name='cost_x10',price=10),
        replace(SCENARIOS[1],name='energy_x100',construction_J_kg=1e10),
        replace(SCENARIOS[1],name='mass_x5',mu=5*MU),
        replace(SCENARIOS[1],name='zero_recycle',recycle=0),
        replace(SCENARIOS[1],name='resource_1pct',resource_kg=.01*MERCURY),
        replace(SCENARIOS[1],name='long_life',depreciation=.002),
        replace(SCENARIOS[1],name='gift_1e21W_3600',gift_W=1e21),
        replace(SCENARIOS[0],name='conservative_gift_1e21W_3600',gift_W=1e21)]:
        r,h=run(variant)
        sens.append(dict(scenario=variant.name,P3600_W=r[3600-2026]['end_P_W'],
                         first_1e24=h.get(1e24,'not by 5000'),peak_W=max(x['end_P_W'] for x in r),
                         limiting3600=r[3600-2026]['bottleneck']))
    write_csv(out/'summary_3600.csv',summary);write_csv(out/'milestones.csv',milestones)
    write_csv(out/'sensitivity.csv',sens)
    (out/'parameters.json').write_text(json.dumps(dict(constants=dict(C=C,L=L,AU=AU,SIGMA=SIGMA,YEAR=YEAR,P0=P0,Y0=Y0,M0=M0,MERCURY=MERCURY,ETA=ETA,T=T,EMISSIVITY=EMISSIVITY,MU=MU,DT_J_kg=DT),scenarios=[asdict(s) for s in SCENARIOS]),indent=2))
    for p in TARGETS: print(static(p))
    print(*summary,sep='\n');print(*milestones,sep='\n');print(*sens,sep='\n')
if __name__=='__main__':main()
