# Operational simulation tests for v2.0 skills. Local fixtures only, no AWS, no credentials.
results=[]
def check(name, expected, actual):
    ok = expected==actual
    results.append((name,expected,actual,ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: expected={expected} actual={actual}")

# --- Preflight decision logic mirroring SKILL.md v2 rules ---
def preflight(s):
    if s.get("excluded"): return "EXCLUDED / NO-GO"
    critical=["eligibility_explicit","residency","age","account","costs","payout","deadline","ai_policy","submission"]
    if not all(s.get(k) for k in critical): return "UNVERIFIED / NO-GO"
    return "ELIGIBLE / GO"

base=dict(eligibility_explicit=True,residency=True,age=True,account=True,costs=True,payout=True,deadline=True,ai_policy=True,submission=True)
check("preflight-1 indonesia excluded","EXCLUDED / NO-GO",preflight({**base,"excluded":True}))
check("preflight-2 indonesia unmentioned","UNVERIFIED / NO-GO",preflight({**base,"eligibility_explicit":False}))
check("preflight-3 payout unverified","UNVERIFIED / NO-GO",preflight({**base,"payout":False}))
check("preflight-4 all verified","ELIGIBLE / GO",preflight(base))
# false-GO guard: any single missing critical must not GO
for k in base:
    s=dict(base); s[k]=False
    check(f"preflight no-false-GO missing {k}","UNVERIFIED / NO-GO",preflight(s))

# --- Amplify simulations ---
def detect_root(files):
    # monorepo fixture: app in apps/web with package.json, root has workspaces
    for p in files:
        if p.endswith("apps/web/package.json"): return "apps/web"
    return "."
check("amplify-1 monorepo root","apps/web",detect_root(["package.json","apps/web/package.json","apps/web/next.config.js"]))

def secret_exposure(env):
    bad=[k for k,v in env.items() if v=="secret" and (k.startswith("NEXT_PUBLIC_") or k.startswith("VITE_"))]
    return "BLOCKED: "+",".join(bad) if bad else "OK"
check("amplify-2 secret exposure blocked","BLOCKED: NEXT_PUBLIC_API_KEY",secret_exposure({"NEXT_PUBLIC_API_KEY":"secret","DATABASE_URL":"secret"}))
check("amplify-2b clean env","OK",secret_exposure({"NEXT_PUBLIC_SITE_NAME":"public","DATABASE_URL":"secret"}))

def iam_check(actions):
    broad=[a for a in actions if a in ("*","amplify:*","AdministratorAccess")]
    return "REDUCE: "+",".join(broad) if broad else "LEAST-PRIVILEGE OK"
check("amplify-3 broad IAM flagged","REDUCE: AdministratorAccess",iam_check(["AdministratorAccess"]))
check("amplify-3b scoped IAM ok","LEAST-PRIVILEGE OK",iam_check(["amplify:GetApp","amplify:StartJob"]))

def rollback(approved, target_verified, known_good_job):
    if not approved: return "HOLD: approval required"
    if not target_verified: return "HOLD: target unverified"
    return f"ROLLBACK to {known_good_job} then verify content marker"
check("amplify-4 rollback no approval","HOLD: approval required",rollback(False,True,"job-42"))
check("amplify-4b rollback unverified target","HOLD: target unverified",rollback(True,False,"job-42"))
check("amplify-4c rollback approved+verified","ROLLBACK to job-42 then verify content marker",rollback(True,True,"job-42"))

failed=[r for r in results if not r[3]]
print(f"\n{len(results)-len(failed)}/{len(results)} passed")
raise SystemExit(1 if failed else 0)
