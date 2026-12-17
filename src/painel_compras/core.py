
import json
DEMO_INPUT={'months': [{'month': '2026-07', 'spend': 18200, 'budget': 20000, 'orders': 42, 'savings': 1400, 'onTimePct': 88}, {'month': '2026-08', 'spend': 21400, 'budget': 20000, 'orders': 47, 'savings': 900, 'onTimePct': 82}, {'month': '2026-09', 'spend': 19800, 'budget': 20500, 'orders': 45, 'savings': 1650, 'onTimePct': 90}, {'month': '2026-10', 'spend': 23100, 'budget': 21000, 'orders': 52, 'savings': 1100, 'onTimePct': 79}, {'month': '2026-11', 'spend': 20500, 'budget': 21000, 'orders': 48, 'savings': 1900, 'onTimePct': 92}, {'month': '2026-12', 'spend': 17600, 'budget': 20000, 'orders': 39, 'savings': 2100, 'onTimePct': 95}], 'goals': {'savingsGoal': 10000, 'onTimeGoalPct': 90, 'budgetAdherenceGoalPct': 95}}
def _r2(n): return round(float(n)+1e-9,2)
def panel(data):
    if not isinstance(data,dict) or not isinstance(data.get("months"),list) or not data["months"]:
        raise ValueError("months must be a non-empty array")
    months=data["months"]; goals=data.get("goals") or {}
    for m in months:
        if not m.get("month"): raise ValueError("each month needs a month label")
        for k in ("spend","budget","orders","savings","onTimePct"):
            if float(m.get(k,-1))<0: raise ValueError(f"{k} must be >= 0 for {m['month']}")
    spend=sum(m["spend"] for m in months); budget=sum(m["budget"] for m in months)
    savings=sum(m["savings"] for m in months); orders=sum(m["orders"] for m in months)
    adherence=_r2(100*sum(1 for m in months if m["spend"]<=m["budget"])/len(months))
    # budget use: 100 = exactly on budget; goal progress rewards staying under.
    budget_use=_r2(spend/budget*100) if budget else 0
    on_time=_r2(sum(m["onTimePct"] for m in months)/len(months))
    savings_goal=float(goals.get("savingsGoal",0) or 0)
    on_time_goal=float(goals.get("onTimeGoalPct",90) or 90)
    adherence_goal=float(goals.get("budgetAdherenceGoalPct",95) or 95)
    goal_progress={
      "savingsPct": _r2(min(100,savings/savings_goal*100)) if savings_goal else None,
      "onTimePct": _r2(min(100,on_time/on_time_goal*100)) if on_time_goal else None,
      "budgetAdherencePct": _r2(min(100,adherence/adherence_goal*100)) if adherence_goal else None}
    vals=[v for v in goal_progress.values() if v is not None]
    overall=_r2(sum(vals)/len(vals)) if vals else 0
    trend=_r2((months[-1]["spend"]-months[0]["spend"])/months[0]["spend"]*100) if months[0]["spend"] else 0
    best=max(months,key=lambda m:m["savings"]); worst=max(months,key=lambda m:m["spend"]-m["budget"])
    rows=[{"month":m["month"],"spend":m["spend"],"budget":m["budget"],"variance":_r2(m["budget"]-m["spend"]),
           "orders":m["orders"],"avgOrder":_r2(m["spend"]/m["orders"]) if m["orders"] else 0,
           "savings":m["savings"],"onTimePct":m["onTimePct"],"overBudget":m["spend"]>m["budget"]} for m in months]
    alerts=[]
    if budget_use>100: alerts.append("spend_above_budget")
    if on_time<on_time_goal: alerts.append("on_time_below_goal")
    if savings_goal and savings<savings_goal: alerts.append("savings_goal_not_reached_yet")
    if not alerts: alerts.append("all_goals_on_track")
    return {"agent":"ara1242","referenceDate":"2026-12-17","months":len(months),"totalSpend":_r2(spend),
      "totalBudget":_r2(budget),"budgetUsePct":budget_use,"budgetAdherencePct":adherence,"totalOrders":orders,
      "avgOrderValue":_r2(spend/orders) if orders else 0,"totalSavings":_r2(savings),
      "savingsRatePct":_r2(savings/(spend+savings)*100) if spend+savings else 0,"avgOnTimePct":on_time,
      "spendTrendPct":trend,"bestSavingsMonth":best["month"],"worstVarianceMonth":worst["month"],
      "goalProgress":goal_progress,"overallGoalPct":overall,"alerts":alerts,"rows":rows}
def demo(): return panel(DEMO_INPUT)
def format_demo(d,lang="en"):
    L={"en":("ARA 1242 Purchasing Panel — demo (fictional months)","Spend","Budget use","Savings","Goals"),
       "pt":("ARA 1242 Painel de Compras — demo (meses fictícios)","Gasto","Uso do orçamento","Economia","Metas"),
       "es":("ARA 1242 Panel de Compras — demo (meses ficticios)","Gasto","Uso del presupuesto","Ahorro","Metas")}
    t,spend,use,sav,goals=L.get(lang,L["en"])
    lines=[f"{t} (2026-12-17)",f"{spend}: {d['totalSpend']} / {d['totalBudget']} · {use}: {d['budgetUsePct']}% · orders {d['totalOrders']}",
      f"{sav}: {d['totalSavings']} ({d['savingsRatePct']}%) · on-time {d['avgOnTimePct']}% · trend {d['spendTrendPct']}%",
      f"{goals}: overall {d['overallGoalPct']}% · "+str(d["goalProgress"]),"Alerts: "+", ".join(d["alerts"])]
    lines+= [f"  {r['month']} spend {r['spend']} budget {r['budget']} variance {r['variance']}" for r in d["rows"]]
    return "\n".join(lines)
def grafico(d):
    bars=[("Goal progress %",d["overallGoalPct"]),("Budget adherence %",d["budgetAdherencePct"]),
          ("Avg on-time %",d["avgOnTimePct"]),("Savings rate %",d["savingsRatePct"]),("Budget use %",min(100,d["budgetUsePct"]))]
    rows=""
    for i,(label,v) in enumerate(bars):
        y=70+i*52; w=int(v*5.2); color="#bef264" if i%2==0 else "#22d3ee"
        rows+=f'<text x="40" y="{y+16}" fill="#eef7dc" font-family="sans-serif" font-size="15">{label}</text><rect x="40" y="{y+24}" width="520" height="16" rx="8" fill="#ffffff22"/><rect x="40" y="{y+24}" width="{w}" height="16" rx="8" fill="{color}"/><text x="575" y="{y+38}" fill="#eef7dc" font-family="sans-serif" font-size="15">{v}</text>\n'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360"><rect width="640" height="360" rx="24" fill="#101a08"/><text x="40" y="42" fill="#f4fbdf" font-family="sans-serif" font-size="22" font-weight="bold">ARA 1242 · Purchasing panel</text>\n{rows}</svg>\n'
