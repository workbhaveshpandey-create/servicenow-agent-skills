# GRC and AI Governance Knowledge

## Core principle

Governance me model draft karta hai, rules verify karte hain, insaan
approve karta hai. Number ya classification kabhi sirf model ke kehne
par final nahi hota.

## Risk and controls

- Har risk ke saath treatment intent clear ho: avoid, mitigate,
  transfer ya accept
- Control coverage teen hisso me rakho: STRONG jab existing control
  sach me cover kare, PARTIAL jab kuch hissa bacha ho, GAP jab control
  hi na ho
- Gap par draft control propose karo, par publish human reviewer kare
- Residual risk hamesha inherent risk se alag dikhao

## Policy governance

- Policy ke naye version me clause-level diff nikalo: added, modified,
  removed
- Har change ka impact controls, attestations aur exceptions par check
  karo
- Source document aur ServiceNow record ke beech drift pakdo
- Approval aur rejection authorized reviewer ke paas rahe

## Compliance intake

- Business user ko GRC ki bhasha nahi aani chahiye. Email ya simple form
  se concern aaye, system use structured record banaye
- Original subject, content aur submitter hamesha preserve karo
- Routing configured rules se ho, agent ke guess se nahi

## AI agent governance

- Har agent registry me onboard ho: owner, model, risk tier, allowed
  actions, blocked actions
- Har action log ho taaki baad me replay aur audit ho sake
- Policy violation par kill switch: agent suspend, GRC issue raise,
  evidence file
- Risk tier use case se banta hai, model ke naam se nahi. Payroll data
  chhune wala agent aur FAQ jawab dene wala agent ek tier ke nahi hain
- Board reporting me har number snapshot se verified ho. Jo check fail
  ho, wo flag ho, chhupaya na jaye

## Evidence

- Evidence kaam hote waqt bane, audit ke waqt dhundna na pade
- Har finding ke saath source record, date aur approver juda ho
- Jo evidence nahi mila, wo bhi likho. Khali jagah chhupana audit me
  sabse buri baat hai
