# Latest ServiceNow releases — plain words me

Last checked: 2026-12-28. Sirf official ServiceNow sources se.
Ye file har hafte refresh hoti hai. Machine-readable version `references/releases.json` hai.
Apne modules ke hisaab se filter karne ke liye chalao:
`python3 scripts/release_radar.py --modules itsm,csm --version "Brazil Patch 4"`

## Abhi ki family release

- Brazil, latest Brazil Patch 4 (2026-12-22).
- Monthly wala Brazil Patch 3m bhi usi din aaya.
- Australia par ho toh patching target Australia Patch 5c W51 hai.
- Zurich par ho toh patching target Zurich Patch 12b W51 hai.
- Source: https://www.servicenow.com/docs/r/release-notes/available-versions.html

## Security — December 2026 CVE batch

- 2026-12-17 ko teen kamzoriyan batayi gayin.
- CVE-2026-138442 (critical): Script sandbox se bahar nikalne ki kamzori thi. Kuch limited misuse bhi dekha gaya, fix se pehle.
- CVE-2026-133518 (medium): Galat access control. Kuch halaton me bina login data badla ja sakta tha.
- CVE-2026-129922 (high): Cross-site scripting. Dusre user ke browser me script chal sakti thi.
- In patch numbers ya usse aage wale versions me teeno fixes hain (hotfix week W46 ya baad ka hona chahiye jab patch number barabar ho). Self-hosted ho toh turant patched version par jao.
- Source: https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765

## Kya naya aaya, aur tumhe kya karna hai

### December 2026 se bahut si AI cheezein default OFF hain (2026-12)

Nayi generative AI skills, AI agents, agentic workflows aur AI specialists apne aap on nahi hote. Jo pehle se chal raha tha, woh on rehta hai. Naya wala khud on karna padta hai.

Kya karo: Upgrade ke baad list banao: kaunsi AI cheez chal rahi thi, kaunsi band mili. Skills AI Admin Hub se on karo, agents aur specialists AI Agent Studio se. Har ek ka owner tay karo, bina owner ke on mat karo.

Source: https://store.servicenow.com/sn_appstore_store.do?_escaped_fragment_=/store/application/ae2a30de771001100175a9077b5a999e

### AI agents ab Otto panel me seedha chal sakte hain (2026-12)

Pehle agent tak workflow ke through jana padta tha. Ab agent ko Otto panel aur Otto assistants ke liye configure karke seedha use kar sakte ho, bina workflow wrapper ke.

Kya karo: Wrapper hatao toh agent ke apne access rules hi gate hain. Pehle agent ke tools aur access check karo, phir panel me do. Read-only se shuru karo.

Source: https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-changes.html

### Now Assist Center ka naya naam AI Admin Center hai (2026-12)

Naam badla hai, kaam wahi hai. Naya Lux look bhi aaya hai, matlab pages aur navigation naye dikhte hain.

Kya karo: Apni team ki guide aur training me purana naam dhoondh kar naya naam likho, taaki log galat jagah na dhoondhein.

Source: https://www.servicenow.com/docs/r/australia/release-notes/rn-summary-changes.html

### CSM ke liye CRM Case Management AI Specialist aaya (2026-12)

Ye ek digital worker hai jo customer cases ki queue se khud case uthata hai, check karta hai, duplicate dhoondhta hai, knowledge padhta hai, phir ya solve karta hai, ya customer se missing cheez mangta hai, ya insaan ko bhej deta hai. Store se AI Specialists for Customer Service Management v1.0 app se aata hai. CSM Prime chahiye. Domain separation abhi supported nahi hai.

Kya karo: Pehle Copilot mode me chalao, matlab woh sirf sujhav de, insaan approve kare. Autopilot default hai, use jaan-bujh kar hi chuno. Jo specialist saath aaya hai uski copy par kaam karo, original ko mat chhedo. Test asli record par hota hai, isliye safe case chuno.

Source: https://www.servicenow.com/community/csm-articles/agentic-workforce-for-csm-crm-case-management-ai-specialist/ta-p/3631319

### EmployeeWorks Web App ka December 2026 release (2026-12)

Employees apni pasand ki cheezein Favorites me rakh sakte hain, chhutti se pehle delegate set kar sakte hain, aur topic pages par rich microsites ban sakte hain. Tasks aur Requests me open aur completed alag-alag dikhta hai.

Kya karo: Plugin ke naam badle hain. Naya Extended plugin ID sn_ex_emp_hub_mw_adv hai. Store me naam nahi, plugin ID match karo. Purana plugin apne aap naye naam se install ho jata hai.

Source: https://www.servicenow.com/community/sn-employeeworks-blog/what-s-new-in-servicenow-employeeworks-web-app-december-2026/ba-p/3630823

### Build Agent ab ServiceNow Studio ka chat panel hai (2026-12)

December 2026 store release (Brazil Patch 4 ke saath) me Build Agent Studio ke andar chat panel ban gaya hai, aur purana IDE ab Studio ka Explorer view hai.

Kya karo: Build ka kaam Studio se karo. Jo bhi Build Agent banaye, use update set me rakho, test karo, aur approval ke bina publish mat karo.

Source: https://www.servicenow.com/community/servicenow-otto-for-creator/build-agent-in-servicenow-getting-started-guide-brazil-ga/ta-p/3629643

### Brazil Patch 4 aur Patch 3m available hain (2026-12-22)

Brazil abhi ki family release hai. Patch 4 aur monthly Patch 3m 22 December 2026 ko aaye. Patch 3m me Store apps ke naye versions bhi hote hain.

Kya karo: Apna version check karo. Patch se peeche ho toh pehle sub-production par test karo, phir production ka plan banao.

Source: https://www.servicenow.com/docs/r/release-notes/available-versions.html
