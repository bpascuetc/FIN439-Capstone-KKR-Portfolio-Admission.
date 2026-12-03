"""Conditional KKR asset-management carve-out budget and linked FCFF; not reported GAAP statements."""
from pathlib import Path
from copy import deepcopy
import json, math, csv
from datetime import date
BASE=Path(__file__).resolve().parent
DISCLAIMER='I am a student, not a financial professional. This document was prepared for FIN 43900 (AI Finance Applications, Purdue) as a class learning exercise. It is not professional investment research or financial advice. I used OpenAI Codex to help with research, analysis, calculations, and drafting. Any remaining errors are my own.'
# All dollar values and FPAUM are USD millions. AUM belongs to clients, not this balance sheet.
HISTORY={
 'private_equity':dict(fpaum_start=119598.,fpaum_end=151239.,fees=1529.169,catchup=17.,advisory=11.4,new_capital=34442.,acquisitions=3214.,distributions=7649.,redemptions=105.,fee_base_reduction=1281.,market_change=3020.),
 'real_assets':dict(fpaum_start=139681.,fpaum_end=163451.,fees=1300.924,catchup=71.1,advisory=5.6,new_capital=34839.,acquisitions=0.,distributions=11668.,redemptions=302.,fee_base_reduction=1908.,market_change=2809.),
 'credit':dict(fpaum_start=252684.,fpaum_end=289454.,fees=1270.748,catchup=0.,advisory=0.,new_capital=60107.,acquisitions=0.,distributions=24977.,redemptions=5968.,fee_base_reduction=0.,market_change=7608.)}
FEE_REVENUE=4100.841+1092.577+181.784
A=dict(new_capital_rate=.20,distribution_rate=.08,redemption_rate=.01,fee_base_reduction_rate=.01,market_change_rate=.02,fee_yield_change=0.,transaction_growth=.05,performance_fee_growth=.05,fee_comp_ratio=940.721/FEE_REVENUE,opex_growth=.05,sbc_ratio=621.974/FEE_REVENUE,tax_rate=.25,ar_ratio=.08,ap_ratio=.04,capex_ratio=160.765/FEE_REVENUE,depreciation_rate=81.4/975.498,opening_operating_cash=1000.,opening_ppe=975.498,base_da_allocation=81.4,wacc=.11,terminal_growth=.03,terminal_roic=.15,valuation_stub=(date(2026,12,31)-date(2026,9,10)).days/365,shares=945.131511,market_reference=100.87,principal_equity=7961.965,ga_equity=11799.440,holdings_equity=3554.516436,excess_cash=4314.264,parent_debt=9298.541,preferred_dividend_claim=220.355626,settlement_claim=250.,carry_equity=0.)
WACC_INPUTS=dict(risk_free=.0495,levered_beta=1.7930,equity_risk_premium=.05,debt_spread=.015,tax_rate=.25,equity_market_value=945.131511*100.87,parent_debt_par=9298.541)
def supported_wacc(c=WACC_INPUTS):
 equity_cost=c['risk_free']+c['levered_beta']*c['equity_risk_premium'];debt_cost=c['risk_free']+c['debt_spread'];total=c['equity_market_value']+c['parent_debt_par']
 return dict(cost_of_equity=equity_cost,pre_tax_cost_of_debt=debt_cost,equity_weight=c['equity_market_value']/total,debt_weight=c['parent_debt_par']/total,wacc=(equity_cost*c['equity_market_value']+debt_cost*(1-c['tax_rate'])*c['parent_debt_par'])/total)
A['wacc']=supported_wacc()['wacc']
# Carry outside fee-related performance revenues is omitted, not capitalized again in the bridge.
SCENARIOS={'base':{},'downside':dict(new_capital_rate=.12,distribution_rate=.10,redemption_rate=.03,fee_base_reduction_rate=.015,market_change_rate=-.02,fee_yield_change=-.01,transaction_growth=-.10,performance_fee_growth=0.,fee_comp_ratio=A['fee_comp_ratio']+.04,wacc=.15,ga_equity=A['ga_equity']*.8,holdings_equity=A['holdings_equity']*.8,principal_equity=A['principal_equity']*.8),'upside':dict(new_capital_rate=.23,distribution_rate=.07,redemption_rate=.005,fee_base_reduction_rate=.005,market_change_rate=.03,transaction_growth=.10,performance_fee_growth=.10,fee_comp_ratio=A['fee_comp_ratio']-.02,wacc=.115)}

def opening(a):
 normalized_fees=sum(h['fees']-h['catchup']-h['advisory'] for h in HISTORY.values())
 revenue=normalized_fees+1092.577+181.784
 cash=a['opening_operating_cash'];ppe=a['opening_ppe'];ar=a['ar_ratio']*revenue;ap=a['ap_ratio']*revenue
 return dict(year=2025,cash=cash,ppe=ppe,ar=ar,ap=ap,equity=cash+ppe+ar-ap,revenue=revenue,transaction=1092.577,performance=181.784,other_cash_opex=720.168-a['base_da_allocation'],fpaum={k:h['fpaum_end'] for k,h in HISTORY.items()})

def validate(a):
 if not all(math.isfinite(v) for v in a.values()):raise ValueError('non-finite input')
 if not -1<a['terminal_growth']<a['wacc'] or a['terminal_roic']<=a['terminal_growth']:raise ValueError('require WACC > g and terminal ROIC > g')
 if not 0<a['valuation_stub']<=1 or a['shares']<=0:raise ValueError('invalid stub/shares')
 for k in ['new_capital_rate','distribution_rate','redemption_rate','fee_base_reduction_rate','fee_comp_ratio','sbc_ratio','tax_rate','ar_ratio','ap_ratio','capex_ratio','depreciation_rate']:
  if not 0<=a[k]<=1:raise ValueError('invalid fraction '+k)
 if a['base_da_allocation']>720.168:raise ValueError('negative cash opex')
 for k in ['fee_yield_change','transaction_growth','performance_fee_growth','opex_growth']:
  if a[k]<=-1:raise ValueError('invalid growth '+k)

def project(a):
 validate(a);prior=opening(a);rows=[]
 for year in range(2026,2031):
  fpaum={};details={};fees=0.
  for k,h in HISTORY.items():
   start=prior['fpaum'][k]
   end=start*(1+a['new_capital_rate']-a['distribution_rate']-a['redemption_rate']-a['fee_base_reduction_rate']+a['market_change_rate'])
   if end<=0:raise ValueError('nonpositive fee base')
   yield0=(h['fees']-h['catchup']-h['advisory'])/((h['fpaum_start']+h['fpaum_end'])/2)
   fee_yield=yield0*(1+a['fee_yield_change'])**(year-2025)
   fee=(start+end)/2*fee_yield
   fees+=fee;fpaum[k]=end
   details[k]=dict(start=start,new_capital=start*a['new_capital_rate'],distributions=start*a['distribution_rate'],redemptions=start*a['redemption_rate'],fee_base_reduction=start*a['fee_base_reduction_rate'],market_change=start*a['market_change_rate'],end=end,fee_yield=fee_yield,management_fees=fee)
  transaction=prior['transaction']*(1+a['transaction_growth']);performance=prior['performance']*(1+a['performance_fee_growth'])
  revenue=fees+transaction+performance
  comp=revenue*a['fee_comp_ratio'];sbc=revenue*a['sbc_ratio']
  other=prior['other_cash_opex']*(1+a['opex_growth']);da=prior['ppe']*a['depreciation_rate']
  ebit=revenue-comp-sbc-other-da;tax=max(ebit,0)*a['tax_rate'];ni=ebit-tax
  ar=revenue*a['ar_ratio'];ap=revenue*a['ap_ratio'];dwc=(ar-ap)-(prior['ar']-prior['ap'])
  capex=revenue*a['capex_ratio'];cfo=ni+da-dwc;fcff=cfo-capex
  r=dict(year=year,fpaum=fpaum,fpaum_details=details,management_fees=fees,transaction=transaction,performance=performance,revenue=revenue,cash_compensation=comp,equity_compensation_cash_equivalent=sbc,other_cash_opex=other,depreciation=da,ebit=ebit,tax=tax,net_income=ni,ar=ar,ap=ap,change_nwc=dwc,capex=capex,cfo=cfo,cfi=-capex,cff=0.,fcff=fcff,cash=prior['cash']+fcff,ppe=prior['ppe']+capex-da,equity=prior['equity']+ni)
  rows.append(r);prior=r
 check(rows,a);return rows

def check(rows,a):
 if len(rows)!=5:raise ValueError('require five statements')
 prior=opening(a)
 for year,r in zip(range(2026,2031),rows):
  if r['year']!=year:raise ValueError('invalid period')
  if not all(math.isfinite(v) for v in r.values() if isinstance(v,(int,float))):raise ValueError('nonfinite statement')
  gaps={'balance':r['cash']+r['ar']+r['ppe']-r['ap']-r['equity'],'cash link':r['cash']-prior['cash']-r['cfo']-r['cfi']-r['cff'],'equity rollforward':r['equity']-prior['equity']-r['net_income'],'PPE':r['ppe']-prior['ppe']-r['capex']+r['depreciation'],'NWC':r['change_nwc']-((r['ar']-r['ap'])-(prior['ar']-prior['ap'])),'FCFF':r['fcff']-(r['ebit']-r['tax']+r['depreciation']-r['capex']-r['change_nwc']),'revenue':r['revenue']-r['management_fees']-r['transaction']-r['performance'],'EBIT':r['ebit']-(r['revenue']-r['cash_compensation']-r['equity_compensation_cash_equivalent']-r['other_cash_opex']-r['depreciation']),'tax':r['tax']-max(0,r['ebit'])*a['tax_rate'],'income':r['net_income']-r['ebit']+r['tax'],'CFO':r['cfo']-r['net_income']-r['depreciation']+r['change_nwc'],'management fees':r['management_fees']-sum(d['management_fees'] for d in r['fpaum_details'].values())}
  for name,gap in gaps.items():
   if abs(gap)>1e-7:raise ValueError(f'FY{year} {name}: {gap}')
  for k,d in r['fpaum_details'].items():
   if abs(d['end']-(d['start']+d['new_capital']-d['distributions']-d['redemptions']-d['fee_base_reduction']+d['market_change']))>1e-6:raise ValueError('FPAUM rollforward')
   if abs(d['start']-prior['fpaum'][k])>1e-6:raise ValueError('FPAUM start')
  if r['cash']<0 or r['ppe']<0:raise ValueError('unfunded carve-out budget')
  prior=r

def value(rows,a):
 validate(a);check(rows,a)
 times=[a['valuation_stub']+i for i in range(5)]
 explicit=sum(r['fcff']*(a['valuation_stub'] if i==0 else 1)/(1+a['wacc'])**times[i] for i,r in enumerate(rows))
 # Terminal growth has an explicit reinvestment cost; do not grow the last FCFF blindly.
 nopat6=max(rows[-1]['ebit'],0)*(1+a['terminal_growth'])*(1-a['tax_rate'])
 reinvestment=nopat6*a['terminal_growth']/a['terminal_roic']
 terminal_fcff=nopat6-reinvestment
 terminal=terminal_fcff/(a['wacc']-a['terminal_growth'])/(1+a['wacc'])**times[-1]
 ev=explicit+terminal
 bridge=a['principal_equity']+a['ga_equity']+a['holdings_equity']+a['excess_cash']-a['parent_debt']-a['preferred_dividend_claim']-a['settlement_claim']+a['carry_equity']
 equity=ev+bridge
 return dict(explicit_pv=explicit,terminal_pv=terminal,terminal_nopat=nopat6,terminal_reinvestment=reinvestment,terminal_fcff=terminal_fcff,enterprise_value=ev,net_equity_bridge=bridge,equity_value=equity,shares=a['shares'],price=equity/a['shares'],terminal_share=terminal/ev if ev else None,valuation_status='CONDITIONAL CARVE-OUT: opening operating balances/allocations and bridge not fully reconciled; faculty left scope defense to student; no explicit waiver')

def reverse(target,a):
 lo,hi=0.,.60
 def calc(rate):
  b=dict(a,new_capital_rate=rate);return value(project(b),b)['price']
 if not calc(lo)<=target<=calc(hi):return None
 for _ in range(80):
  mid=(lo+hi)/2
  if calc(mid)<target:lo=mid
  else:hi=mid
 rate=(lo+hi)/2;return dict(new_capital_rate=rate,net_fpaum_growth=rate-a['distribution_rate']-a['redemption_rate']-a['fee_base_reduction_rate']+a['market_change_rate'],reproduced_price=calc(rate),target=target)

def tests():
 for h in HISTORY.values():
  assert abs(h['fpaum_start']+h['new_capital']+h['acquisitions']-h['distributions']-h['redemptions']-h['fee_base_reduction']+h['market_change']-h['fpaum_end'])<1e-7
 assert abs(sum(h['fpaum_end'] for h in HISTORY.values())-604144)<1e-7
 assert abs(sum(h['fees'] for h in HISTORY.values())-4100.841)<1e-7
 assert abs(FEE_REVENUE-940.721-720.168-3714.313)<1e-7
 r=project(A);v=value(r,A)
 assert value(r,dict(A,wacc=A['wacc']+.01))['price']<v['price']<value(r,dict(A,wacc=A['wacc']-.01))['price']
 assert value(r,dict(A,terminal_growth=.02))['price']<v['price']<value(r,dict(A,terminal_growth=.04))['price']
 assert value(r,dict(A,ga_equity=0))['price']<v['price']
 for k in ['cash','equity','fcff','change_nwc','revenue','ebit','tax','cfo','management_fees']:
  bad=deepcopy(r);bad[0][k]+=1
  try:value(bad,A)
  except ValueError:pass
  else:raise AssertionError('corruption accepted '+k)
 try:project(dict(A,wacc=.03))
 except ValueError:pass
 else:raise AssertionError('invalid g/wacc accepted')
 # Signed negative FCFF stays in PV if there is a financed opening buffer.
 stress=dict(A,capex_ratio=.8,opening_operating_cash=100000.)
 sr=project(stress);assert sr[0]['fcff']<0;value(sr,stress)
 # AUM is not an owned asset and cannot support a balancing plug.
 for r0 in r:assert set(r0).isdisjoint({'aum_asset','policyholder_cash'})
 print('PASS historical FPAUM/FRE reconciliation, all statement links, WACC/g and bridge directions, corruptions refused, signed negative FCFF, invalid perpetuity.')

def markdown(rows):
 groups={'Income statement':['management_fees','transaction','performance','revenue','cash_compensation','equity_compensation_cash_equivalent','other_cash_opex','depreciation','ebit','tax','net_income'],'Operating balance sheet (allocated budget)':['cash','ar','ppe','ap','equity'],'Cash-flow statement and FCFF':['cfo','cfi','cff','change_nwc','capex','fcff']}
 text=[]
 for name,fields in groups.items():
  text+=['## '+name,'','| USD millions | '+' | '.join(str(r['year']) for r in rows)+' |','|---|'+'---:|'*5]
  for k in fields:text+=['| '+k+' | '+' | '.join(f'{r[k]:,.3f}' for r in rows)+' |']
  text+=['']
 return '\n'.join(text)

def main():
 out=BASE/'output';out.mkdir(exist_ok=True);tests();res={}
 for name,changes in SCENARIOS.items():
  a=dict(A,**changes);r=project(a);v=value(r,a);res[name]=dict(assumptions=a,statements=r,valuation=v)
  (out/(name+'_statements.md')).write_text('# Conditional asset-management '+name+'\n\nAllocated operating budget, not reported or audited carve-out GAAP statements. Client FPAUM is off balance sheet.\n\n'+markdown(r)+'\n\n'+DISCLAIMER+'\n')
  print(f"{name}: EV {v['enterprise_value']:.3f}; equity {v['equity_value']:.3f}; price {v['price']:.4f}; terminal share {v['terminal_share']:.2%}")
 grid=[dict(wacc=w,g=g,price=value(res['base']['statements'],dict(A,wacc=w,terminal_growth=g))['price']) for w in [.11,.12,A['wacc'],.14,.15] for g in [.02,.03,.04]]
 rev=reverse(A['market_reference'],A)
 assert res['downside']['valuation']['price']<res['base']['valuation']['price']<res['upside']['valuation']['price']
 (out/'results.json').write_text(json.dumps(dict(status='CONDITIONAL / FACULTY RESPONSE RECEIVED; NO ELIGIBILITY WAIVER',historical_inputs=HISTORY,wacc_inputs=WACC_INPUTS,wacc_calculation=supported_wacc(),scenarios=res,wacc_growth_grid=grid,reverse_fpaum=rev),indent=2)+'\n')
 with (out/'forecasts.csv').open('w',newline='') as f:
  fields=['scenario']+[k for k,v in res['base']['statements'][0].items() if isinstance(v,(int,float))];w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for name,rr in res.items():
   for r in rr['statements']:w.writerow(dict(scenario=name,**{k:r[k] for k in fields if k!='scenario'}))
 print('Reverse FPAUM solve:',rev)
if __name__=='__main__':main()
