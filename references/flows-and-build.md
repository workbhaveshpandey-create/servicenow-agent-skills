# Flows and Build Knowledge

## Build ka golden rule

Plan pehle, approval phir, build uske baad, test hamesha. Har build ek
update set ya scoped app ke andar ho taaki rollback aur promotion saaf
rahe. Base system tables ko customize karna last resort hai.

## Flow Designer

- Trigger types: record create/update, scheduled, application,
  inbound email, REST, catalog task, SLA, knowledge feedback
- Har flow me error handling rakho. Flow fail ho toh kisko pata chalega,
  ye design ka hissa hai, baad ki soch nahi
- Approvals ke liye Ask for Approval action, reminder aur escalation
  ke saath. Approval atka rahe toh flow atka rehta hai
- Subflows reuse ke liye banao, copy-paste flows maintenance ka dard hain
- Flow variables aur data pills ka naam saaf rakho, baad me debug asaan
  hota hai
- Long-running flows me wait conditions soch kar rakho, instance par
  bojh padta hai
- Har flow ke saath ATF test likho jo happy path aur ek failure path
  dono cover kare

## Tables and data model

- Nayi table banane se pehle dekho existing table extend ho sakti hai
  kya. Table sprawl upgrade ko mushkil banata hai
- Reference fields display value ke saath socho, warna reports me
  sys_id dikhega
- Mandatory, read-only aur visible ka faisla dictionary, UI policy aur
  client script teeno jagah consistent rakho. Asli enforcement server
  side par hai, client side sirf UX hai
- ACLs least privilege se banao. Role design pehle, ACL baad me
- Business rules me order aur when (before/after/async) soch kar rakho.
  Before rule me current.update() kabhi nahi

## Catalog

- Har catalog item ke peeche flow ya workflow, approval aur fulfillment
  group clear ho
- Variables standard rakho taaki reporting aur reuse asaan ho
- Unused items ko retire karo, clutter user ko confuse karta hai aur
  licence discussion me bhi aata hai

## Scripting

- Script Includes reuse ke liye, business rules patle rakho
- GlideRecord query me hamesha limit aur index-friendly conditions
- REST integrations me retry, timeout aur error logging design ka hissa
- Secrets kabhi code me nahi. Credential store ya vault use karo

## ATF and testing

- Har build ke saath automated test: record create, flow trigger,
  approval, notification, ACL check
- Test data cleanup step rakho warna instance bhar jayega
- Test fail ho toh build done nahi hai, chahe demo chal raha ho

## Update sets and promotion

- Ek feature, ek update set. Naam me date aur maksad
- Preview aur collision check promotion se pehle hamesha
- Production promotion user ki approval aur change record ke saath
- Rollback plan pehle se likho: kaunsa update set back out hoga aur
  data ka kya hoga

## Story to Build process

1. User story padho aur acceptance criteria nikalo
2. Tables, fields, references aur ACL design karo
3. Flow steps, approvals aur notifications design karo
4. Catalog ya UI surface decide karo
5. Tests ki list banao
6. Pura plan user ko dikhao aur approval lo
7. Update set me build karo, tests chalao, result report karo
