# swap case of word 
# n = input("Enter the string: ")
# seen =''
# for i in n :
#   if i .islower():
#     seen+=i.upper()
#   elif i .isupper():
#     seen+=i.lower()
# print(seen)
#+======================================
#method 2 
# n=input("enter thr string : ")
# print(n.swapcase())
#-------------------------------------------
#Question 35: Linear Search
# l=[10,13,5,13,14]
# target=13
# found =False 
# for i in range(len(l)):
#     if l[i]==target:
#       print(l[i])
#       print("index value :",i)
#     found=True 
# if  not found:
#       print("not found ")
#-------------------------------------------------
# Question 36 — Count even and odd numbers
# numbers=[12,7,4,9,6,3,10]    
# evenCnt=0
# oddCnt=0
# for i in  numbers :
#     if i%2==0:
#         evenCnt+=1
#     else :
#         oddCnt+=1
# print("even count:",evenCnt,"odd count:",oddCnt)
#---------------------------------------------------------
#Question 37: Element frequency using a dictionary.
# numbers = [2, 3, 2, 5, 3, 2, 7]
# dic={}
# for i in numbers:
#   if i in dic:
#     dic[i]+=1
#   else :
#     dic[i]=1
# print(dic)
#--------------------------------------------------------
#Question 38 — Common elements of two lists (using sets)

# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]
# s1=set(a)
# s2=set(b)

# print(s1.intersection(s2))
#--------------------------------------------------------
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))
#--------------------------------------------------
#Question 40: Two Sum (Brute Force).
# numbers = [2, 7, 11, 15]
# target = 9
# found =False 
# for i in range(len(numbers)):
#     j=i+1
#     for j in range (i+1,len(numbers)):
#             if numbers[j]==target-numbers[i]:
#                 print(numbers[i])
#                 print(numbers[j])
#                 found=True
                 
# if  not found:
#   print(" number not found ")
#---------------------------------------------------
#Question 41 — Flatten a nested list
# nested = [[1, 2], [3, 4], [5, 6]]
# lst=[]
# for i in  nested:
#   for j in i :
#     lst.append(j)

# print(lst)
#--------------------------------------------------
#Question 42: Transpose a Matrix.