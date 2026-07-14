fruit_Basket1={'mango','apple','banana','pineapple','pear','kiwi'}
fruit_Basket2={'banana','orange','peach','apple'}

fruit_Basket1.add('orange')
print("Basket1 after adding orange:",fruit_Basket1)

common_fruits=fruit_Basket1.intersection(fruit_Basket2)
print("Fruits in both baskets:",common_fruits)

import array as arr
fruit_counts=arr.array("i",[3,5,2,4])
print("fruit counts array:",fruit_counts)

fruit_counts.insert(0,1)
fruit_counts.append(6)
print("fruit counts after adding items:",fruit_counts)

count_of_four=fruit_counts.count(4)
print("number of time 4 appears:",count_of_four)

fruit_counts.reverse()
print("reversed fruit count array:",fruit_counts)

print("")
print("=============================CLASS FRUIT BASKET ORGANIZER============================")
print("====================================== BY ARJUN =====================================")
print("Basket1:",fruit_Basket1)
print("Basket2:",fruit_Basket2)
print("Shared fruits:",common_fruits)
print("Fruit counts:",fruit_counts)
print("=====================================================================================")