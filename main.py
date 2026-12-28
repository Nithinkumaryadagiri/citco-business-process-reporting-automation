"""Business Process Reporting and SLA Automation.

Synthetic learning project. Standard library only, no external services.
"""

from collections import Counter, defaultdict
def analyse_tasks(tasks,sla_hours=48):
    breaches=[]; by_team=defaultdict(list); status=Counter()
    for t in tasks:
        status[t["status"]]+=1; by_team[t["team"]].append(t)
        if t["status"]!="done" and t["age_hours"]>sla_hours:
            breaches.append({"task_id":t["task_id"],"team":t["team"],"age_hours":t["age_hours"],"overdue_by":t["age_hours"]-sla_hours})
    teams={}
    for team,rows in by_team.items():
        done=sum(r["status"]=="done" for r in rows)
        teams[team]={"total":len(rows),"done":done,"completion_rate":round(done/len(rows),3),
                     "average_age_open":round(sum(r["age_hours"] for r in rows if r["status"]!="done")/max(1,sum(r["status"]!="done" for r in rows)),1)}
    return {"status_counts":dict(status),"sla_breaches":sorted(breaches,key=lambda x:-x["overdue_by"]),"teams":teams}
DEMO=[{"task_id":"T1","team":"Entity Data","status":"open","age_hours":72},
      {"task_id":"T2","team":"Entity Data","status":"done","age_hours":10},
      {"task_id":"T3","team":"Client Reporting","status":"in_progress","age_hours":20}]


def main():
    import pprint
    if "demo_result" in globals():
        pprint.pprint(demo_result())
    else:
        fn=None
        for name in ("summarise","analyse_tasks","analyse_logs","audit","check_partitions","triage_batch","merge_records"):
            if name in globals(): fn=globals()[name]; break
        pprint.pprint(fn(DEMO))

if __name__=="__main__":
    main()
