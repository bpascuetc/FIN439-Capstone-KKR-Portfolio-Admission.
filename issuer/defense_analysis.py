"""Adversarial valuation tests: omitted carry, market residual, allocations, intersegment fees and bull reversal."""
from pathlib import Path
import json, math
from copy import deepcopy
from . import am_model as m
BASE=Path(__file__).resolve().parent
# FY2025 10-K pp.101,104,125. Net clawback effect is approximately $207m, not the gross $344.231m.
CARRY_REPORTED=1879.512-1387.776
CARRY_CLAWBACK_ADDBACK=207.0
NORMALIZED_CARRY=CARRY_REPORTED+CARRY_CLAWBACK_ADDBACK

def carry_value(a,net_start=NORMALIZED_CARRY,growth=.10,cash_conversion=.80,clawback=0.):
 if not all(math.isfinite(x) for x in [net_start,growth,cash_conversion,clawback]):raise ValueError('nonfinite carry')
 if net_start<0 or growth<=-1 or not 0<=cash_conversion<=1 or clawback<0:raise ValueError('invalid carry assumptions')
 flows=[]
 for i in range(5):
  net=net_start*(1+growth)**(i+1)
  # Already net of performance compensation. Full AM SBC is charged in fee-franchise model.
  after_tax=net*(1-a['tax_rate'])*cash_conversion
  flows.append(after_tax)
 times=[a['valuation_stub']+i for i in range(5)]
 explicit=sum(cf*(a['valuation_stub'] if i==0 else 1)/(1+a['wacc'])**times[i] for i,cf in enumerate(flows))
 # A dated one-off shock is discounted in full; it is not prorated by the FY2026 stub.
 explicit-=clawback/(1+a['wacc'])**a['valuation_stub']
 terminal=flows[-1]*(1+a['terminal_growth'])/(a['wacc']-a['terminal_growth'])/(1+a['wacc'])**times[-1]
 return dict(net_start=net_start,growth=growth,cash_conversion=cash_conversion,one_off_clawback_cash_shock=clawback,annual_after_tax_cash=flows,explicit_pv=explicit,terminal_pv=terminal,value=explicit+terminal,scope='normalized net realized performance-income scenario, not vintage cash reconciliation; no separate accrued-carry addition')

def total_value(a,carry_growth=.10,carry_cash_conversion=.80,carry_start=NORMALIZED_CARRY,annual_owner_cash_reserve=0.,clawback=0.):
 fee=m.value(m.project(a),a);carry=carry_value(a,carry_start,carry_growth,carry_cash_conversion,clawback)
 # Financing/capital-call cash stress; no asset credit assumed here, so not a fair-value impairment estimate.
 reserve_pv=sum(annual_owner_cash_reserve*(a['valuation_stub'] if i==0 else 1)/(1+a['wacc'])**(a['valuation_stub']+i) for i in range(5))
 price=(fee['equity_value']+carry['value']-reserve_pv)/a['shares']
 return dict(fee_value=fee,carry=carry,owner_cash_reserve_pv=reserve_pv,total_equity=fee['equity_value']+carry['value']-reserve_pv,price=price)

def calculate():
 out=BASE/'output';out.mkdir(exist_ok=True)
 # Reconcile clawback normalization and reject the mistaken gross addback.
 assert abs(CARRY_REPORTED-491.736)<1e-7
 assert abs(NORMALIZED_CARRY-698.736)<1e-7
 cases={}
 for name,changes in m.SCENARIOS.items():
  a=dict(m.A,**changes)
  growth={'downside':0.,'base':.10,'upside':.20}[name]
  conversion={'downside':.5,'base':.8,'upside':1.}[name]
  cases[name]=total_value(a,growth,conversion)
 bull_a=dict(m.A,new_capital_rate=.30,distribution_rate=.07,redemption_rate=.005,fee_base_reduction_rate=.005,market_change_rate=.03,transaction_growth=.10,performance_fee_growth=.10,fee_comp_ratio=m.A['fee_comp_ratio']-.02,wacc=.10,ga_equity=m.A['ga_equity']*1.5,holdings_equity=m.A['holdings_equity']*1.5,principal_equity=m.A['principal_equity']*1.10)
 bull=total_value(bull_a,.25,1.)
 cases['bull_reversal']=bull
 base=cases['base'];target=m.A['market_reference']*m.A['shares']
 fee_gap=target-base['fee_value']['equity_value']
 unit_carry=carry_value(m.A,net_start=1.)['value']
 residual=dict(market_equity=target,fee_plus_other_equity=base['fee_value']['equity_value'],unmodeled_value_required=fee_gap,unmodeled_value_per_share=fee_gap/m.A['shares'],modeled_carry_value=base['carry']['value'],remaining_value_after_modeled_carry=target-base['total_equity'],required_starting_normalized_net_carry=fee_gap/unit_carry,required_carry_multiple_of_normalized=fee_gap/unit_carry/NORMALIZED_CARRY,warning='Residual includes all omitted assets/claims, timing, allocation errors and model misspecification; it is not pure market-implied carry or proof the market is wrong.')
 # Robustness to explicit allocation alternatives, with same bridge and carry settings.
 sensitivities=[]
 def add(label,a,**kwargs):
  r=total_value(a,**kwargs)
  sensitivities.append(dict(test=label,price=r['price'],delta=r['price']-base['price']))
 for d in [0.,40.7,81.4]:add('D&A allocation '+str(d),dict(m.A,base_da_allocation=d,depreciation_rate=d/m.A['opening_ppe']))
 for ar in [.04,.16]:add('AR/revenue '+str(ar),dict(m.A,ar_ratio=ar))
 for ap in [.02,.08]:add('AP/revenue '+str(ap),dict(m.A,ap_ratio=ap))
 for capex in [.015,.06]:add('Capex/revenue '+str(capex),dict(m.A,capex_ratio=capex))
 for roic in [.08,.25]:add('Terminal ROIC '+str(roic),dict(m.A,terminal_roic=roic))
 for w in [.10,.15]:add('WACC '+str(w),dict(m.A,wacc=w))
 for tax in [.20,.30]:add('Tax '+str(tax),dict(m.A,tax_rate=tax))
 add('GA residual before listed book adjustments',dict(m.A,ga_equity=28503.995-21455.088))
 for mult in [.5,1.5,2.]:add('GA book multiple '+str(mult),dict(m.A,ga_equity=m.A['ga_equity']*mult))
 for taxhaircut in [0.,1291.795]:add('Principal tax haircut '+str(taxhaircut),dict(m.A,principal_equity=8611.965-taxhaircut))
 add('No new carry cash',m.A,carry_cash_conversion=0.)
 add('Carry grows 20%, full cash',m.A,carry_growth=.20,carry_cash_conversion=1.)
 add('Annual $500m owner cash reserve',m.A,annual_owner_cash_reserve=500.)
 add('Annual $1000m owner cash reserve',m.A,annual_owner_cash_reserve=1000.)
 add('Repeat $207m net clawback shock',m.A,clawback=207.)
 # Intersegment accounting: changing internal fee cannot create value if both sides are measured consistently.
 transfer_change=100.;tax=.25;caprate=.10
 manager_gain=transfer_change*(1-tax)/caprate
 insurance_loss=-transfer_change*(1-tax)/caprate
 assert abs(manager_gain+insurance_loss)<1e-9
 intersegment=dict(illustrative_fee_change=100.,manager_value_change=manager_gain,insurer_value_change=insurance_loss,total_value_change=manager_gain+insurance_loss,warning='Matched-rate after-tax teaching identity; actual legal taxes, expense costs, regulation and discount rates differ. It tests double counting, not GA fair value.')
 # Simple known-answer component: zero growth, same full-year discount, 100 after-tax carry forever at 10%.
 known=carry_value(dict(m.A,tax_rate=0.,wacc=.10,terminal_growth=0.,valuation_stub=1.),net_start=100.,growth=0.,cash_conversion=1.)
 assert abs(known['value']-1000.)<1e-8
 assert total_value(m.A,carry_cash_conversion=0.)['price']==m.value(m.project(m.A),m.A)['price']
 assert abs((base['price']-total_value(m.A,clawback=207.)['price'])*m.A['shares']-207/(1+m.A['wacc'])**m.A['valuation_stub'])<1e-7
 assert base['price']>base['fee_value']['price']
 assert total_value(m.A,annual_owner_cash_reserve=500.)['price']<base['price']
 assert cases['downside']['price']<base['price']<cases['upside']['price']
 assert bull['price']>m.A['market_reference'],'Bull case must demonstrate recommendation could reverse; do not tune silently'
 # Peer denominator normalization: compare pre/post SBC without hiding either convention.
 from . import ev_comparison as ev
 raw=ev.calculate();bx_sbc=1412.703+30.543;kkr_sbc=621.974
 after_sbc_bx=raw['bx_manager_ev']/(raw['bx_adjusted_manager_earnings']-bx_sbc)
 after_sbc_kkr=raw['kkr_residual_manager_ev']/(raw['kkr_adjusted_manager_earnings']-kkr_sbc)
 kkr_normalized_den=raw['kkr_adjusted_manager_earnings']+CARRY_CLAWBACK_ADDBACK-kkr_sbc
 after_sbc_implied=(after_sbc_bx*kkr_normalized_den+m.A['principal_equity']+m.A['ga_equity']+m.A['holdings_equity']+m.A['excess_cash']-m.A['parent_debt']-m.A['preferred_dividend_claim']-m.A['settlement_claim'])/m.A['shares']
 peers=dict(raw=raw,bx_equity_compensation=bx_sbc,kkr_equity_compensation=kkr_sbc,bx_after_sbc_multiple=after_sbc_bx,kkr_after_sbc_multiple=after_sbc_kkr,kkr_normalized_after_sbc_denominator=kkr_normalized_den,normalized_single_peer_reference=after_sbc_implied,qualification='BX equity-compensation figures from FY2025 release printed p.32; KKR clawback normalized net, not gross. No assertion BX normalization exhaustive, no peer range; claims and dates still differ.')
 result=dict(carry_reported=CARRY_REPORTED,carry_clawback_net_normalization=CARRY_CLAWBACK_ADDBACK,carry_normalized=NORMALIZED_CARRY,cases=cases,bull_assumptions=bull_a,residual=residual,sensitivities=sensitivities,intersegment_identity=intersegment,peer_definition_bridge=peers,status='Retrospective class scenarios, not complete verified whole-KKR valuation. Faculty left defense to student; no explicit eligibility waiver.')
 (out/'defense_results.json').write_text(json.dumps(result,indent=2)+'\n')
 for k,v in cases.items():print(k,'including carry',round(v['price'],4))
 print('Required residual net carry base',round(residual['required_starting_normalized_net_carry'],3),'multiple',round(residual['required_carry_multiple_of_normalized'],3))
 print('PASS carry perpetuity known answer, no-carry identity, owner-reserve direction, normalized net clawback, matched internal transfer and bull reversal.')
 return result
if __name__=='__main__':calculate()
