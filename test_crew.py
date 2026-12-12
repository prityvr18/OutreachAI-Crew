from src.cold_outreach.crew import ColdOutreachCrew

outreach = ColdOutreachCrew()

result = outreach.run(
    mode="find_prospects",
    industry="Healthcare",
    region="India",
    seed_hint="Healthcare companies interested in AI automation"
)

#display the final result

print("\n========FINAL OUTREACH RESULT ==========")
print(result)


