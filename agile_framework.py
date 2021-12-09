import numpy as np
DIMENSIONS={"market_sensitivity":["demand_sensing","customer_feedback_loop","market_response_time"],
            "process_integration":["info_sharing","process_alignment","collaborative_planning"],
            "network_based":["virtual_enterprise","partner_flexibility","shared_capacity"],
            "delivery_speed":{"cycle_time":"inverse","on_time":"direct","flexibility":"direct"}}
def assess(scores):
    dim_scores={}
    for dim in ["market_sensitivity","process_integration","network_based"]:
        metrics=DIMENSIONS[dim]
        dim_scores[dim]=round(np.mean([scores.get(m,50) for m in metrics]),1)
    dim_scores["delivery_speed"]=round(np.mean([scores.get("cycle_time_score",50),scores.get("on_time",50),scores.get("flexibility",50)]),1)
    overall=np.mean(list(dim_scores.values()))
    maturity="Leader" if overall>=80 else "Advanced" if overall>=65 else "Developing" if overall>=50 else "Beginning"
    gaps={d:round(80-s,1) for d,s in dim_scores.items() if s<80}
    return {"dimension_scores":dim_scores,"overall":round(overall,1),"maturity":maturity,"gaps":gaps}
if __name__=="__main__":
    scores={"demand_sensing":75,"customer_feedback_loop":60,"market_response_time":70,
            "info_sharing":80,"process_alignment":55,"collaborative_planning":65,
            "virtual_enterprise":40,"partner_flexibility":50,"shared_capacity":45,
            "cycle_time_score":70,"on_time":85,"flexibility":60}
    r=assess(scores)
    print(f"Maturity: {r['maturity']} ({r['overall']})")
    for d,s in r["dimension_scores"].items(): print(f"  {d}: {s}")
