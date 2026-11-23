P = []
def para(text, *scenes):
    P.append({"text": text.strip(), "scenes": list(scenes)})

# 0
para("""Quick question before we start. How do you track your business money right now? A notebook, an app, a shoebox of receipts, or nothing at all? Tell me in the comments. Today I'll show you a free spreadsheet that turns ten minutes a week into a monthly summary, a running cash balance and a full profit and loss statement.""",
 {"at":0,"type":"photo","img":"bookkeeping","k":"FREE BOOKKEEPING SPREADSHEET","h":"Where does your money go?","sub":"10 minutes a week, real numbers"},
 {"at":1,"type":"cards","k":"YOUR ANSWER?","items":[["Notebook","Pen and paper"],["App","Software"],["Shoebox","Receipts pile"],["Nothing","Hope for the best"]]},
 {"at":4,"type":"list","k":"WHAT YOU GET","items":["Monthly summary","Running cash balance","Full-year profit and loss","Free: Excel + Google Sheets"]})

# 1
para("""Here's the thing. Most small businesses don't need accounting software on day one. What you need is a clean, consistent record of every dollar that comes in and every dollar that goes out. A good spreadsheet does that surprisingly well, and it costs nothing. This one works in Excel, Google Sheets and LibreOffice, with no sign-up.""",
 {"at":0,"type":"photo","img":"freelance","k":"DAY ONE","h":"You don't need software yet","sub":"You need a clean record of every dollar"},
 {"at":4,"type":"cards","k":"WORKS IN","items":[["Excel","Windows + Mac"],["Google Sheets","Free, online"],["LibreOffice","Free, offline"]]})

# 2
para("""The workbook has five tabs, and you only type on two of them. Start Here holds your business name, the year and your opening cash. Categories has 21 ready-made income and expense categories you can rename. Transactions has room for 1,000 entries. Then two tabs build themselves: the Monthly Summary and the Profit and Loss. There are no macros, no locked cells and no hidden sheets.""",
 {"at":0,"type":"table","k":"FIVE TABS","head":["Tab","What it does","You type?"],"rows":[["Start Here","Name, year, opening cash","Yes"],["Categories","21 ready-made, rename freely","Optional"],["Transactions","Up to 1,000 entries","Yes"],["Monthly Summary","Builds itself","No"],["Profit & Loss","Builds itself","No"]]},
 {"at":5,"type":"big","k":"NO TRICKS","v":"0 macros","sub":"No locked cells, no hidden sheets"})

# 3
para("""Let's set it up with a real example. Meet Sam, who runs a small design studio and also sells prints online. Step one: on Start Here, Sam types the business name, the year 2026, and an opening cash balance of $5,000. That's the combined balance of the business bank accounts on January 1. The year matters, because only transactions dated in that year are counted.""",
 {"at":0,"type":"photo","img":"etsy","k":"REAL EXAMPLE","h":"Meet Sam","sub":"Design studio + online print sales"},
 {"at":2,"type":"cards","k":"STEP 1: START HERE","items":[["Sam's Studio","Business name"],["2026","Year tracked"],["$5,000","Opening cash"]]})

# 4
para("""Step two: tailor the categories. The defaults cover most service businesses and small online stores, like sales, service income, rent, software, advertising and payment fees. Rename them to match how you think. But resist the urge to create forty tiny categories. Ten to fifteen expense categories is the sweet spot: detailed enough to see where money goes, simple enough that you'll stay consistent.""",
 {"at":0,"type":"list","k":"STEP 2: CATEGORIES","items":["Sales","Service income","Rent","Software & subscriptions","Advertising & marketing","Bank & payment fees"]},
 {"at":4,"type":"big","k":"THE SWEET SPOT","v":"10 to 15","sub":"Expense categories, not 40"})

# 4b
para("""Not sure where to start? Here are starter categories by business type. A freelancer might use software, phone and internet, home office, advertising, contractors and travel. An online store needs inventory and materials, platform fees, payment fees, shipping and packaging. A contractor tracks materials, subcontractors, equipment rental, vehicle and fuel, and permits. A cleaning or lawn care business tracks labor, supplies, fuel, equipment repairs and insurance. Then match the names to how your tax preparer groups things.""",
 {"at":0,"type":"photo","img":"trucking","k":"BY BUSINESS TYPE","h":"Starter categories","sub":"Pick a starting point, then rename"},
 {"at":1,"type":"table","k":"STARTER EXPENSE CATEGORIES","head":["Business","Start with"],"rows":[["Freelancer","Software, phone, home office, ads, travel"],["Online store","Inventory, platform + payment fees, shipping"],["Contractor","Materials, subs, equipment, vehicle, permits"],["Cleaning / lawn","Labor, supplies, fuel, repairs, insurance"]]})

# 5
para("""Step three: record transactions. One row per money movement: the date, a short description you'll understand in six months, the category from a dropdown, the amount, and how it was paid. Sam's January looks like this. An invoice for $2,800 comes in. Rent of $1,200 goes out. Software is $65. Online print sales bring in $1,100, and the card processor takes $28 in fees.""",
 {"at":0,"type":"photo","img":"booth","k":"STEP 3: TRANSACTIONS","h":"One row per money movement","sub":"Date, description, category, amount"},
 {"at":2,"type":"table","k":"SAM'S JANUARY","head":["Description","Category","Amount"],"rows":[["Invoice #1003","Service income","$2,800"],["Office rent","Rent","$1,200"],["Accounting software","Software","$65"],["Online sales week 1","Sales","$1,100"],["Processing fees","Bank & payment fees","$28"]]})

# 6
para("""Two rules keep the numbers right. First, always type positive amounts. A $1,200 rent payment is entered as 1,200 with the category Rent, and the category is what makes it an expense. The sheet actually blocks negative numbers on purpose. Second, always use the dropdown. If a category doesn't match the list, the row shows Check category in red and stays out of the totals until you fix it.""",
 {"at":0,"type":"cards","k":"TWO RULES","items":[["Positive","Always type positive amounts"],["Dropdown","Always pick the category from the list"]]},
 {"at":5,"type":"big","k":"TYPO GUARD","v":"Check category","sub":"Shown in red, left out of totals"})

# 7
para("""Now the fun part. Step four: the Monthly Summary updates the moment you add a row. Over six months, Sam brings in $24,160 and spends $9,721. That's a net profit of $14,439, a profit margin of 59.8%, and an average profit of about $2,407 a month. You never typed a formula. The sheet did all of it.""",
 {"at":0,"type":"photo","img":"cashflow","k":"STEP 4: MONTHLY SUMMARY","h":"It builds itself","sub":"Updates the moment you add a row"},
 {"at":2,"type":"calc","k":"SAM: JANUARY TO JUNE","lines":[["Total income","$24,160"],["Total expenses","−$9,721"],["Profit margin","59.8%"]],"total":["Net profit","$14,439"]},
 {"at":4,"type":"big","k":"AVERAGE PER MONTH","v":"$2,407","sub":"Net profit, January to June"})

# 8
para("""The summary also tracks cash. January starts at $5,000. Every month after that starts with the previous month's closing cash, and closing cash is opening cash plus that month's profit. By the end of June, Sam's cash balance is $19,439. That one number is the key to step five.""",
 {"at":0,"type":"table","k":"RUNNING CASH BALANCE","head":["Month","Start","End"],"rows":[["January","$5,000","$7,247"],["February","$7,247","$10,534"],["March","$10,534","$12,128"],["April","$12,128","$14,425"],["May","$14,425","$17,072"],["June","$17,072","$19,439"]]},
 {"at":3,"type":"big","k":"END OF JUNE","v":"$19,439","sub":"Cash, per the spreadsheet"})

# 9
para("""Step five: reconcile with your bank every month. This is the step most people skip, and it's the one that makes your books trustworthy. Compare the end of month cash in the sheet with the closing balance on your bank statement. If they don't match, something is missing, doubled, or typed wrong. Find it now while the month is fresh, not in April.""",
 {"at":0,"type":"photo","img":"araging","k":"STEP 5: RECONCILE","h":"Sheet vs. bank statement","sub":"Every month, while it's fresh"},
 {"at":3,"type":"list","k":"IF THEY DON'T MATCH","items":["A missing transaction","A payment entered twice","A typo in an amount","A personal expense mixed in"]})

# 10
para("""So how do the formulas work? You don't need to know, but it helps. The Type column looks up each category with INDEX and MATCH, so it knows income from expense. The monthly totals use SUMIFS with real dates, from the first day of the month to the last, using EOMONTH. That's what keeps December of last year out of this January.""",
 {"at":0,"type":"cards","k":"UNDER THE HOOD","items":[["INDEX + MATCH","Income or expense?"],["SUMIFS","Totals per category per month"],["EOMONTH","Last day of each month"]]},
 {"at":4,"type":"photo","img":"bookkeeping","k":"REAL DATES","h":"No mixing up the years","sub":"Last December stays out of this January"})

# 11
para("""Profit is not the same as money you can spend. Sam's $14,439 is before income tax and before any money Sam takes out personally. If you're self-employed, set some aside for self-employment tax. On $14,439 of profit, that's $2,040.17, at 15.3% on 92.35% of profit, before income tax.""",
 {"at":0,"type":"photo","img":"setax","k":"CAREFUL","h":"Profit isn't spending money","sub":"Tax and owner draws come out of it"},
 {"at":2,"type":"calc","k":"SET ASIDE FOR SE TAX","lines":[["Net profit","$14,439.00"],["× 92.35%","$13,334.42"],["× 15.3%","$2,040.17"]],"total":["Self-employment tax","$2,040.17"]})

# 12
para("""Now the mistakes that throw small business books off. Mistake one: mixing personal and business money. No spreadsheet fixes that, so use a separate account. Mistake two: treating owner withdrawals as expenses. Money you take out for yourself isn't a business cost. Add an owner draws category and ignore it when you judge profit. Mistake three: entering the same payment twice, once when you send the invoice and again when it's paid. This sheet is cash basis, so record income only when the money arrives.""",
 {"at":0,"type":"list","k":"COMMON MISTAKES","items":["Mixing personal + business money","Owner draws counted as expenses","The same payment entered twice","Vague descriptions","Waiting until tax season"]},
 {"at":5,"type":"photo","img":"selfemployed","k":"OWNER DRAWS","h":"Your pay isn't a business cost","sub":"Track it, but don't count it as expense"})

# 13
para("""Mistake four: vague descriptions. Amazon could mean supplies, inventory or a birthday present. Write what it was for. Mistake five: waiting until tax season. Ten minutes every Friday beats a lost weekend in March.""",
 {"at":0,"type":"cards","k":"WRITE IT CLEARLY","items":[["Bad","\"Amazon\""],["Good","\"Printer ink for client proofs\""]]},
 {"at":3,"type":"photo","img":"cleaning","k":"THE HABIT","h":"10 minutes every Friday","sub":"Beats a lost weekend in March"})

# 14
para("""When should you move beyond a spreadsheet? It's a great fit for a few dozen to a few hundred transactions a month and one or two bank accounts. It starts to strain when you need to track unpaid invoices and bills, manage inventory, run payroll, or handle sales tax in several states. That's when software or a bookkeeper saves more than it costs.""",
 {"at":0,"type":"table","k":"SPREADSHEET OR SOFTWARE?","head":["Situation","Best fit"],"rows":[["Up to a few hundred rows a month","Spreadsheet"],["1 or 2 bank accounts","Spreadsheet"],["Unpaid invoices + bills","Software"],["Inventory or payroll","Software"],["Sales tax in several states","Software or bookkeeper"]]},
 {"at":3,"type":"photo","img":"lawn","k":"GROWING UP","h":"Your habits move with you","sub":"Same categories, bigger tools"})

# 15
para("""The spreadsheet is free on bookkeepingsheets.com, along with a self-employment tax calculator and a simpler tracker for freelancers. The link is in the description. So, how do you track your money today? Tell me in the comments, and subscribe for more money math every week.""",
 {"at":0,"type":"list","k":"FREE ON BOOKKEEPINGSHEETS.COM","items":["Small business bookkeeping spreadsheet","Self-employed income + expense tracker","Self-employment tax calculator","Bank reconciliation template"]},
 {"at":2,"type":"outro","h":"How do you track it today?","sub":"Tell me in the comments · Subscribe for weekly money math","url":"bookkeepingsheets.com"})

if __name__ == "__main__":
    import json, re
    w = sum(len(p["text"].split()) for p in P)
    print("paragraphs", len(P), "words", w)
    for i, p in enumerate(P):
        sents = re.split(r'(?<=[.!?])\s+', p["text"])
        for s in p["scenes"]:
            assert s["at"] < len(sents), (i, s["at"], len(sents))
            print(i, s["at"], s["type"], s.get("k"), "|", sents[s["at"]][:70])
    json.dump(P, open("plan_src.json", "w"), indent=1)
