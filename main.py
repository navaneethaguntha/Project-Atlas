score_groups=[[4,6],[3,2]]

total=0
results=[]

for scores in score_groups:
	for score in scores:
		total+=score
	results.append(total)
print(results)
