# Orchestrator simulation tests. Local fixtures only.
results=[]
def check(name, expected, actual):
    ok=expected==actual; results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}: expected={expected} actual={actual}")

class Task:
    def __init__(self,id,skill=None,deps=(),needs_approval=False):
        self.id=id; self.skill=skill; self.deps=deps; self.needs_approval=needs_approval; self.status="PENDING"
class Project:
    def __init__(self,tasks,criteria):
        self.tasks={t.id:t for t in tasks}; self.criteria=criteria; self.evidence={}
    def runnable(self,t):
        return all(self.tasks[d].status=="COMPLETED" for d in t.deps)
    def run(self,tid,available_skills,approved=False,skill_ok=True):
        t=self.tasks[tid]
        if not self.runnable(t): t.status="BLOCKED"; return t.status
        if t.needs_approval and not approved: t.status="BLOCKED"; return "BLOCKED: approval required"
        if t.skill and t.skill not in available_skills: t.status="BLOCKED"; return "BLOCKED: skill not found"
        t.status="RUNNING"
        if not skill_ok: t.status="FAILED"; return t.status
        t.status="COMPLETED"; return t.status
    def complete(self):
        if all(self.evidence.get(c) for c in self.criteria) and all(t.status=="COMPLETED" for t in self.tasks.values()):
            return "COMPLETED"
        return "NOT COMPLETED"

# 1 single skill
p=Project([Task(1,"competition-eligibility-preflight")],["decision"])
check("1 single-skill run","COMPLETED",p.run(1,{"competition-eligibility-preflight"}))
# 2 multi-skill dependency order
p=Project([Task(1,"competition-eligibility-preflight"),Task(2,"aws-amplify-deployment-engineer",deps=(1,))],["live"])
check("2 dependency blocks early start","BLOCKED",p.run(2,{"aws-amplify-deployment-engineer"}))
p.run(1,{"competition-eligibility-preflight"})
check("2b dependency satisfied","COMPLETED",p.run(2,{"aws-amplify-deployment-engineer"}))
# 3 missing skill
p=Project([Task(1,"nonexistent-skill")],["x"])
check("3 missing skill","BLOCKED: skill not found",p.run(1,set()))
# 4 specialist failure not hidden
p=Project([Task(1,"aws-amplify-deployment-engineer")],["live"])
check("4 specialist failure","FAILED",p.run(1,{"aws-amplify-deployment-engineer"},skill_ok=False))
check("4b failed project not completed","NOT COMPLETED",p.complete())
# 5 interrupted then resumed from status
p=Project([Task(1,"a"),Task(2,"b",deps=(1,))],["done"])
p.run(1,{"a"}); saved={t.id:t.status for t in p.tasks.values()}
p2=Project([Task(1,"a"),Task(2,"b",deps=(1,))],["done"])
for t in p2.tasks.values(): t.status=saved[t.id]
check("5 resume keeps completed","COMPLETED",p2.tasks[1].status)
check("5b resume runs next","COMPLETED",p2.run(2,{"b"}))
# 6 approval required
p=Project([Task(1,"aws-amplify-deployment-engineer",needs_approval=True)],["live"])
check("6 approval gate","BLOCKED: approval required",p.run(1,{"aws-amplify-deployment-engineer"}))
check("6b approved runs","COMPLETED",p.run(1,{"aws-amplify-deployment-engineer"},approved=True))
# 7 acceptance criteria unmet
p=Project([Task(1,"a")],["evidence-a","evidence-b"]); p.run(1,{"a"}); p.evidence={"evidence-a":True}
check("7 criteria unmet","NOT COMPLETED",p.complete())
# 8 full success with evidence
p.evidence={"evidence-a":True,"evidence-b":True}
check("8 full success","COMPLETED",p.complete())

print(f"\n{sum(results)}/{len(results)} passed")
raise SystemExit(0 if all(results) else 1)
