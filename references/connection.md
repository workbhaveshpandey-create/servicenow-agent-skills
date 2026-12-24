# Connection Reference

## Principle

Connection pehle, tool baad me. Ek connection banta hai, phir saare tools
usi par chalte hain. Muse ke paas apna computer hai, isliye scripts,
snapshots aur scheduled scans wahi chalte hain. Data user ke environment
se bahar nahi jata.

## Onboarding flow

1. User se instance URL lo, jaise `https://company.service-now.com`.
2. Credentials secure vault se lo. Chat me password kabhi nahi.
   OAuth sabse best hai. Warna ek dedicated least-privilege service
   account use karo, kisi insaan ka personal account nahi.
3. Connection test chalao:
   `python3 scripts/sn_connect.py --instance <url>`
   Credentials environment variables se aate hain jo vault inject karta
   hai: `SN_USER` aur `SN_PASS`, ya `SN_TOKEN` bearer token ke liye.
4. Capability discovery karo. Ye tables probe karo aur report karo
   kaunsi readable hain:
   - `cmdb_ci` CMDB ke liye
   - `incident`, `problem`, `change_request` ITSM ke liye
   - `sc_cat_item` catalog ke liye
   - `sys_user`, `sys_user_group` ownership ke liye
   - `sn_risk_risk`, `sn_compliance_policy`, `sn_compliance_control`
     GRC ke liye, agar plugin active ho
   - `sys_update_set` build tracking ke liye
5. Profile save karo: instance naam, URL, timezone, mode (read-only ya
   write-approved), accessible tables, last scan date.
6. User ko saaf batao kya chal sakta hai aur kya access ki wajah se nahi.

## API basics

- Table API: `GET /api/now/table/<table>?sysparm_limit=...`
- Query: `sysparm_query` encoded query format me, jaise
  `active=true^priority=1`
- Fields: `sysparm_fields=name,sys_id,owned_by` se sirf zaroori fields lo
- Pagination: `sysparm_limit` aur `sysparm_offset`, bade scans me
  hamesha page karo, ek saath lakhon records mat kheecho
- Aggregate API counts ke liye Table API se sasta padta hai:
  `GET /api/now/stats/<table>?sysparm_count=true`
- Har request par timeout rakho aur 429 aane par ruk jao, retry storm
  kabhi nahi

## Jab connection block ho

Kuch enterprise instances IP allowlist, VPN ya SSO ke peeche hote hain.
Tab teen fallback hain:

- CSV export mode: user table export de, analysis locally ho
- MID Server ya approved proxy ke through route
- User ke apne browser session se read-only check, approval ke saath

Jo check CSV se nahi ho sakta, wo saaf bolo. Guess kabhi mat karo.

## Modes

- Read-only mode default hai. Saare scans, reports aur plans isi me hote
  hain.
- Write mode user alag se approve karta hai, ek task ke liye ya ek
  session ke liye. Har write se pehle plan aur rollback dikhao.
- Production instance par pehla run hamesha read-only. Naye tools pehle
  PDI ya sub-production par test karo.
