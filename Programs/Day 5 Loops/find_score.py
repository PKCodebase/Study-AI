scores = [12,43,34,54,45,65,56,46]
# total_scores = sum(scores)
# print(total_scores)

# sum = 0
# for score in scores:
#     sum += score
# print (sum)

# max = max(scores)
# print(max)
#
# min = min(scores)
# print(min)

max_score = 0
for score in scores:
    if score > max_score:
        max_score = score
print(max_score)