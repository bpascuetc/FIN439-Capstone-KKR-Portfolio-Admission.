"""Qualified single-peer manager EV / adjusted fee-and-carry earnings diagnostic."""
from pathlib import Path
import json, math
BASE=Path(__file__).resolve().parent
# BX FY2025 source: Jan 29, 2026 issuer release, printed pp.4,17,24,31-33.
# KKR: saved FY2025 10-K p.101 and historical June-2026/Sep-10 equity bridge.
BX=dict(price=125.41,economic_shares=1228.769322,parent_debt=12446.820,cash=2631.,operating_cash_floor=1000.,treasury_other=8668.705,gp_investments=2906.759,fre=5737.537,realized_performance=2815.529,performance_comp=1090.595)
KKR=dict(price=100.87,economic_shares=945.131511,net_equity_bridge=17861.288810,fre=3714.313,realized_performance=1879.512,performance_comp=1387.776)
def calculate(bx=BX,kkr=KKR):
 if not all(math.isfinite(x) for x in [*bx.values(),*kkr.values()]):raise ValueError('nonfinite input')
 if bx['economic_shares']<=0 or kkr['economic_shares']<=0:raise ValueError('invalid share basis')
 bx_den=bx['fre']+bx['realized_performance']-bx['performance_comp']
 kkr_den=kkr['fre']+kkr['realized_performance']-kkr['performance_comp']
 if min(bx_den,kkr_den)<=0:raise ValueError('nonpositive earnings')
 bx_ev=bx['price']*bx['economic_shares']+bx['parent_debt']-max(0,bx['cash']-bx['operating_cash_floor'])-bx['treasury_other']-bx['gp_investments']
 kkr_ev=kkr['price']*kkr['economic_shares']-kkr['net_equity_bridge']
 mult=bx_ev/bx_den;implied=(mult*kkr_den+kkr['net_equity_bridge'])/kkr['economic_shares']
 return dict(bx_manager_ev=bx_ev,bx_adjusted_manager_earnings=bx_den,bx_ev_multiple=mult,kkr_residual_manager_ev=kkr_ev,kkr_adjusted_manager_earnings=kkr_den,kkr_ev_multiple=kkr_ev/kkr_den,kkr_single_peer_implied_price=implied,status='QUALIFIED DIAGNOSTIC: Sep 10 prices; BX Dec 2025 and KKR Jun 2026 balance/share snapshots; pre-SBC; other claims not fully reconciled; not a peer range')
def main():
 r=calculate();assert abs(r['bx_adjusted_manager_earnings']-7462.471)<1e-8
 assert abs(r['kkr_adjusted_manager_earnings']-4206.049)<1e-8
 # Exchangeable units are mandatory; using only public common shares understates EV.
 assert calculate(dict(BX,economic_shares=783.183010))['bx_manager_ev']<r['bx_manager_ev']
 assert calculate(dict(BX,parent_debt=BX['parent_debt']+100))['bx_manager_ev']>r['bx_manager_ev']
 assert calculate(dict(BX,treasury_other=BX['treasury_other']+100))['bx_manager_ev']<r['bx_manager_ev']
 out=BASE/'output';out.mkdir(exist_ok=True)
 (out/'ev_comparison.json').write_text(json.dumps(dict(bx_inputs=BX,kkr_inputs=KKR,results=r),indent=2)+'\n')
 print(json.dumps(r,indent=2));print('PASS identical denominator scope, debt/investment directions, all-economic-unit capitalization.')
if __name__=='__main__':main()
