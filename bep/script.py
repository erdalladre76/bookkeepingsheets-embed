P = []
def para(text, *scenes):
    P.append({"text": text.strip(), "scenes": list(scenes)})

# 0 hook
para("""Quick question before we start. If you sell something for $45, and your rent and bills are $6,000 a month, how many sales do you need just to stop losing money? Take a guess and put your number in the comments. By the end of this video you'll know the exact answer, and how to work out your own.""",
 {"at":0,"type":"photo","img":"etsy","k":"BREAK-EVEN POINT","h":"How many sales to stop losing money?","sub":"$45 price, $6,000 of monthly costs"},
 {"at":2,"type":"big","k":"YOUR GUESS","v":"? sales","sub":"Tell me in the comments"},
 {"at":3,"type":"photo","img":"cashflow","k":"TODAY","h":"The exact answer","sub":"And how to find your own"})

# 1 what it is
para("""Your break-even point is the level of sales where total revenue equals total costs, so profit is exactly zero. Below it, you lose money every month. Above it, every extra sale adds to profit. You can measure it in units, meaning how many products or jobs you must sell, or in sales dollars, meaning how much revenue you need. It's one of the most useful numbers a small business can know.""",
 {"at":0,"type":"cards","k":"WHAT IT MEANS","items":[["Below","Losing money"],["Break-even","Profit = $0"],["Above","Every sale adds profit"]]},
 {"at":3,"type":"cards","k":"TWO WAYS TO MEASURE","items":[["Units","How many sales or jobs"],["Dollars","How much revenue"]]})

# 2 fixed vs variable
para("""To find it, split your costs into two groups. Fixed costs stay the same no matter how much you sell: rent, insurance, software subscriptions, salaries, loan payments and accounting fees. Variable costs rise with every sale: materials, packaging, shipping, payment processing fees, sales commissions, and hourly labor for each job. If you're not sure where a cost belongs, ask yourself one question. If I sold nothing this month, would I still pay it? If yes, it's fixed.""",
 {"at":0,"type":"photo","img":"bookkeeping","k":"STEP 1","h":"Split your costs in two","sub":"Fixed and variable"},
 {"at":1,"type":"table","k":"FIXED VS. VARIABLE","head":["Fixed (monthly)","Variable (per sale)"],"rows":[["Rent","Materials"],["Insurance","Packaging + shipping"],["Software","Card + platform fees"],["Salaries, loan payments","Commissions, hourly labor"]]},
 {"at":3,"type":"big","k":"THE TEST","v":"Sold nothing?","sub":"Still pay it = fixed cost"})

# 3 contribution margin
para("""Next comes the most important idea in this video: the contribution margin. That's your selling price minus the variable cost of one sale. It's what each sale contributes toward paying your fixed costs. Once the fixed costs are covered, the contribution margin becomes profit. Here's the whole formula. Break-even units equal fixed costs divided by the contribution margin per unit.""",
 {"at":0,"type":"cards","k":"CONTRIBUTION MARGIN","items":[["Price","What the customer pays"],["− Variable cost","What one sale costs you"],["= Contribution","What each sale adds"]]},
 {"at":4,"type":"big","k":"THE FORMULA","v":"Fixed ÷ margin","sub":"= break-even units"})

# 4 worked example
para("""Let's run the real numbers. A small shop has $6,000 of fixed costs a month. It sells a product for $45, and each one costs $18 in materials, packaging and fees. So the contribution margin is $45 minus $18, which is $27 per sale. Divide $6,000 by $27 and you get 222.2. You can't sell part of a product, so always round up. The answer is 223 sales a month.""",
 {"at":0,"type":"photo","img":"booth","k":"REAL EXAMPLE","h":"A small shop","sub":"$6,000 fixed costs a month"},
 {"at":1,"type":"calc","k":"THE MATH","lines":[["Selling price","$45"],["− Variable cost","$18"],["= Contribution per sale","$27"],["$6,000 ÷ $27","222.2"]],"total":["Break-even (round up)","223 sales"]},
 {"at":6,"type":"big","k":"BREAK-EVEN","v":"223 sales","sub":"Per month, just to reach $0 profit"})

# 5 dollars + table
para("""In dollars, divide the contribution by the price. $27 out of $45 is 60%. That's the contribution margin ratio. Then $6,000 divided by 60% equals $10,000 of sales a month. Look at what happens around that line. At 200 sales the shop loses $600. At 223 it makes $21. At 300 it makes $2,100. Every sale past break-even adds the full $27 to profit.""",
 {"at":0,"type":"calc","k":"BREAK-EVEN IN DOLLARS","lines":[["$27 ÷ $45","60%"],["$6,000 ÷ 60%","$10,000"]],"total":["Sales needed per month","$10,000"]},
 {"at":4,"type":"table","k":"AROUND THE LINE","head":["Sales","Revenue","Total costs","Profit"],"rows":[["150","$6,750","$8,700","−$1,950"],["200","$9,000","$9,600","−$600"],["223","$10,035","$10,014","$21"],["250","$11,250","$10,500","$750"],["300","$13,500","$11,400","$2,100"]],"hl":2})

# 6 profit target
para("""Breaking even isn't the goal, of course. You want profit. So add your target profit to the fixed costs. If the shop wants $3,000 of profit a month, that's $6,000 plus $3,000, which is $9,000, divided by $27. That's 333.3, so 334 sales a month.""",
 {"at":0,"type":"photo","img":"selfemployed","k":"THE REAL GOAL","h":"Break-even isn't the finish line","sub":"Add the profit you want"},
 {"at":2,"type":"calc","k":"UNITS FOR A $3,000 PROFIT","lines":[["$6,000 + $3,000","$9,000"],["$9,000 ÷ $27","333.3"]],"total":["Sales needed","334 a month"]})

# 7 owner pay mistake
para("""And here's the mistake most owners make. They forget their own pay. If you need to take $4,000 a month out of the business to live, that's part of the target. Then the shop needs $10,000 divided by $27, which is 370.4, so 371 sales a month. That's 148 more than the break-even number. Leave your pay out, and the business can look healthy while you're working for free.""",
 {"at":0,"type":"photo","img":"setax","k":"MISTAKE #1","h":"Forgetting your own pay","sub":"Working for free looks like break-even"},
 {"at":2,"type":"calc","k":"WITH A $4,000 OWNER PAY","lines":[["$6,000 + $4,000","$10,000"],["$10,000 ÷ $27","370.4"]],"total":["Sales needed","371 a month"]},
 {"at":4,"type":"big","k":"THE GAP","v":"+148 sales","sub":"Versus plain break-even"})

# 8 price change
para("""Now let's use break-even to make decisions. First, test a price change. Raise the price from $45 to $50, and the contribution jumps from $27 to $32. Break-even drops from 223 sales to 188. That's 35 fewer sales every month, from a $5 change.""",
 {"at":0,"type":"photo","img":"freelance","k":"DECISION 1","h":"Test a price change","sub":"$45 → $50"},
 {"at":2,"type":"cards","k":"RAISE THE PRICE $5","items":[["$27 → $32","Contribution per sale"],["223 → 188","Break-even sales"],["−35","Fewer sales needed"]]})

# 9 new hire
para("""Second, check a new fixed cost before you commit. Thinking about a part-time helper at $1,500 a month? Divide it by your contribution margin. $1,500 divided by $27 is 55.6, so you'd need about 56 more sales every month just to pay for that person. Will they help you sell 56 more? If not, wait.""",
 {"at":0,"type":"photo","img":"cleaning","k":"DECISION 2","h":"Can you afford a hire?","sub":"$1,500 a month helper"},
 {"at":2,"type":"calc","k":"COST OF A NEW HIRE","lines":[["New fixed cost","$1,500"],["÷ $27 contribution","55.6"]],"total":["Extra sales needed","56 a month"]})

# 10 small variable costs
para("""Mistake number two: leaving out small variable costs. Card processing fees of around 3% sound tiny. But 3% of $45 is $1.35, which cuts the contribution to $25.65 and pushes break-even from 223 to 234 sales. Offer free shipping at $6 an order, and the contribution falls to $21, and break-even jumps to 286. Small costs per sale add up fast.""",
 {"at":0,"type":"photo","img":"etsy","k":"MISTAKE #2","h":"Small costs per sale","sub":"Fees and free shipping add up"},
 {"at":1,"type":"table","k":"WHAT SMALL COSTS DO","head":["Change","Contribution","Break-even"],"rows":[["Starting point","$27.00","223"],["+ 3% card fees","$25.65","234"],["+ $6 free shipping","$21.00","286"]]})

# 11 what-if table from site
para("""Here's a simple what-if table. Start with $6,000 of fixed costs, a $50 price and $20 of variable cost. Each sale contributes $30, so break-even is 200 units. Raise the price 10% to $55, and break-even falls to 172. But if your supplier raises costs by $5, it climbs to 240. Add $1,000 of fixed costs, and it's 234. Small changes in margin matter more than most owners expect.""",
 {"at":0,"type":"table","k":"WHAT-IF","head":["Change","Contribution","Break-even"],"rows":[["Starting point ($50 / $20)","$30","200"],["Price +10% to $55","$35","172"],["Variable cost +$5","$25","240"],["Fixed costs +$1,000","$30","234"]]},
 {"at":6,"type":"photo","img":"trucking","k":"THE LESSON","h":"Watch your margin","sub":"It moves break-even the most"})

# 12 service business
para("""What if you sell time instead of products? Then one billable hour is your unit. Say a freelancer has $3,000 of monthly fixed costs for software, insurance and a coworking desk. They bill $75 an hour and lose about $5 an hour to payment and platform fees. That's a $70 contribution per hour. $3,000 divided by $70 means 43 billable hours a month just to cover costs. Add a $4,000 monthly pay target, and it's 100 billable hours.""",
 {"at":0,"type":"photo","img":"gig","k":"SERVICE BUSINESS","h":"Your unit is one billable hour","sub":"Same formula, different unit"},
 {"at":4,"type":"calc","k":"FREELANCER BREAK-EVEN","lines":[["$75 rate − $5 fees","$70 an hour"],["$3,000 ÷ $70","43 hours"],["($3,000 + $4,000) ÷ $70","100 hours"]],"total":["Billable hours a month","100"]})

# 12b excel
para("""You can also do this in Excel or Google Sheets with one formula. Put your fixed costs in cell B1, your price in B2 and your variable cost in B3. Then type ROUNDUP of B1 divided by B2 minus B3, with zero decimals. That gives you break-even units, already rounded up. For break-even sales in dollars, divide B1 by the contribution margin ratio, which is B2 minus B3, divided by B2. Change any input and the answer updates instantly.""",
 {"at":0,"type":"table","k":"SET UP THREE CELLS","head":["Cell","What goes in","Example"],"rows":[["B1","Fixed costs per month","$6,000"],["B2","Selling price","$45"],["B3","Variable cost per sale","$18"]]},
 {"at":2,"type":"calc","k":"EXCEL / GOOGLE SHEETS","lines":[["Units","=ROUNDUP(B1/(B2-B3),0)"],["Sales $","=B1/((B2-B3)/B2)"]],"total":["Result","223 units · $10,000"]},
 {"at":5,"type":"photo","img":"lawn","k":"PLAY WITH IT","h":"Change one number at a time","sub":"Watch break-even move"})

# 13 use it: weekly target + limits
para("""Finally, turn the number into something you can track. 223 sales a month is about 52 a week, or 8 a day if you're open every day. Put that on a sticky note. And remember, break-even assumes your price and costs per sale stay the same. Use it as a planning guide, and check your real results every month in your profit and loss statement.""",
 {"at":1,"type":"cards","k":"MAKE IT TRACKABLE","items":[["223","Sales a month"],["≈ 52","Sales a week"],["≈ 8","Sales a day"]]},
 {"at":3,"type":"photo","img":"araging","k":"A PLANNING GUIDE","h":"Check it against real results","sub":"Every month, in your P&L"})

# 14 calculator
para("""If you want to skip the math, I built a free break-even calculator on bookkeepingsheets.com. Enter your fixed costs, your price and your cost per sale, add a profit target if you like, and it shows break-even in units and dollars, plus a full table. The link is in the description.""",
 {"at":0,"type":"photo","img":"paycheck","k":"FREE TOOL","h":"Free break-even calculator","sub":"bookkeepingsheets.com"},
 {"at":1,"type":"list","k":"ENTER 3 NUMBERS","items":["Fixed costs per month","Selling price","Variable cost per sale","Optional: target profit"]})

# 15 recap
para("""Quick recap. Split costs into fixed and variable. Price minus variable cost is your contribution margin. Fixed costs divided by that margin is your break-even, always rounded up. Add your own pay and your profit goal. And test every price change or new expense against it. So, did you guess 223? Tell me in the comments, and subscribe for more money math every week.""",
 {"at":0,"type":"list","k":"RECAP","items":["Split fixed and variable costs","Price − variable = contribution","Fixed ÷ contribution = break-even","Add your pay + profit goal","Test every change against it"]},
 {"at":6,"type":"outro","h":"Did you guess 223?","sub":"Tell me in the comments · Subscribe for weekly money math","url":"bookkeepingsheets.com"})

if __name__ == "__main__":
    import json, re
    w = sum(len(p["text"].split()) for p in P)
    out = ["paragraphs %d words %d" % (len(P), w)]
    for i, p in enumerate(P):
        sents = re.split(r'(?<=[.!?])\s+', p["text"])
        for s in p["scenes"]:
            assert s["at"] < len(sents), (i, s["at"], len(sents))
            out.append("%d %d %s %s | %s" % (i, s["at"], s["type"], s.get("k"), sents[s["at"]][:70]))
    json.dump(P, open("plan_src.json", "w"), indent=1)
    print("\n".join(out))
