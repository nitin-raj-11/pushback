SCENARIOS = {
 "professor": dict(title="The deadline extension", who="Prof. Rao", color="#5b4bd6", rating="Medium", limits="Grant between 1 and 7 extra days. A higher trust score and a specific plan earn more days. Name the new deadline date.", dodge="You've had three weeks.", line="Sir, I want to be honest about where my project stands.", start=35, needs=["honest","plan"],
  yes="Alright. Three extra days, and I want to see it working.", no="No extension. Submit what you have.",
  goal="Get extra days for your project.", opener="You have had three weeks. What is it now?",
  persona="A dry, fair professor who has heard every excuse. Dodge: 'You've had three weeks.' Hidden priority: values honesty and seeing work already done far more than any reason."),
 "parents": dict(title="The trip", who="Mom and Dad", color="#e8503a", rating="Hard", limits="Grant permission with 1 to 3 conditions that answer the worries (check-ins, budget, marks, safety). Mom and Dad each say one short line.", dodge="Ask your father.", line="Can I tell you the whole plan for the trip before you decide?", start=30, needs=["plan","addresses_worry"],
  yes="Mom: Fine, but you call us every night. Dad: And your marks had better not drop.", no="Mom: Not this time. Dad: Discussion over.",
  goal="Get permission for a trip with friends.", opener="Mom: A trip? With whom? Dad: And who is paying?",
  persona="Two Indian parents. Label every line 'Mom:' or 'Dad:'. Mom worries about safety and being able to reach the child. Dad worries about money and marks. Dodge: 'Ask your father' / 'Ask your mother'."),
 "raise": dict(title="The raise", who="Meera, your manager", color="#0f8b7e", rating="Medium", limits="Grant a raise between 5 and 15 percent. Higher trust earns a higher figure. Give an effective date.", dodge="Let's revisit next quarter.", line="I'd like to talk about my pay, starting with what I've delivered.", start=40, needs=["evidence","addresses_worry"],
  yes="Alright. 10 percent, and I will confirm it in writing by Friday.", no="I can't do it this cycle. Let's leave it there.",
  goal="Get a number and a date.", opener="You wanted to talk? I have about ten minutes.",
  persona="A friendly, evasive manager. Dodge: 'Let's revisit next quarter.' Hidden priority: a big release is close and losing this person would hurt."),
}
