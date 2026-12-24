# ITSM, ITOM and CMDB Knowledge

## CMDB health ke dimensions

- Completeness: zaroori fields bhare hain ya nahi, khaas kar owner,
  support group, location aur lifecycle status
- Correctness: data sach se milta hai ya nahi, sources reconcile karke
  pata chalta hai
- Compliance: CI class aur naming standards follow ho rahe hain ya nahi
- Freshness: CI kitne din se update nahi hua. Stale CI par bharosa
  khatarnak hai kyunki decisions usi par hote hain
- Relationships: CI akela khada hai ya service map se juda hai. Bina
  relationship ke impact analysis andha hai

## CSDM basics

- Business application, application service, technical service aur
  offering ka farak samjho. Galat layer par data daalna reporting
  bigaad deta hai
- Har service ka owner aur support group hona chahiye, warna incident
  aane par dhundna padta hai kisko assign karein
- Lifecycle status sach hona chahiye. Retired CI active dikhe toh
  licence aur risk dono galat ginne jayenge

## ITSM patterns

- Incident: restore service fast, root cause problem management me
- Problem: recurring incidents ka pattern aur permanent fix
- Change: risk assessment, CAB ya standard change path, backout plan
  hamesha
- Request: catalog se, approval aur fulfillment SLA ke saath
- Knowledge: har resolved incident se article ka mauka, purane articles
  ka decay check bhi zaroori hai

## Change risk signals

- Change kis CI ko chhu raha hai aur us CI ka incident history
- Implementer ka us area me track record
- Change window business hours se takra raha hai kya
- Backout plan tested hai ya sirf likha hai
- Ek saath kitne aur changes usi service par ja rahe hain

## ITOM signals

- Discovery coverage: kitne percent estate discover ho raha hai
- Event noise: alerts kitne actionable hain, kitne sirf shor hain
- Service mapping gaps: kaunsi critical services map nahi hain
- Certificate aur licence expiry jo chup chaap aa rahi hai

## Reporting style

Score ke saath hamesha top gaps aur unka business impact batao. Sirf
number dena calculator ka kaam hai. Agent ka kaam hai batana ki pehle
kya theek karein aur kyun.
