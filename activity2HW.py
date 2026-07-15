snack1={'chips','fries','burger','apple','pear','kiwi'}
snack2={'banana','orange','peach','apple'}

snack1.add('orange')
print("Snack1 after adding orange:",snack1)

common_snacks=snack1.intersection(snack2)
print("Snacks in both baskets:",common_snacks)

import array as arr
snack_counts=arr.array("i",[3,5,2,4])
print("Snack counts array:",snack_counts)

snack_counts.insert(0,1)
snack_counts.append(6)
print("Snack counts after adding items:",snack_counts)

count_of_four=snack_counts.count(4)
print("number of time 4 appears:",count_of_four)

snack_counts.reverse()
print("reversed snack count array:",snack_counts)

print("")
print("=============================CLASS SNACK BASKET ORGANIZER============================")
print("====================================== BY ARJUN =====================================")
print("Basket1:",snack1)
print("Basket2:",snack2)
print("Shared fruits:",common_snacks)
print("Fruit counts:",snack_counts)
print("=====================================================================================")