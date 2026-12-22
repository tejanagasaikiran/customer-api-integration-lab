import hashlib
def map_record(r):
    return {"external_id":r["id"],"full_name":r["name"].strip(),"email":r["email"].lower(),"status":r["state"].lower()}
def idempotency_key(r): return hashlib.sha256((r["external_id"]+r["email"]).encode()).hexdigest()[:16]
def sync(records, fail_ids=()):
    sent=[]; failed=[]
    for raw in records:
        r=map_record(raw); key=idempotency_key(r)
        (failed if r["external_id"] in fail_ids else sent).append({**r,"idempotency_key":key})
    return {"sent":sent,"failed":failed,"retryable":len(failed)}
if __name__=="__main__":
    print(sync([{"id":"1","name":" Asha ","email":"ASHA@EXAMPLE.COM","state":"ACTIVE"}], fail_ids=()))
