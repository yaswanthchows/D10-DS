# x=[1,2,3,4,5]
# x[2]=20
# x.append(8)
# x.insert(2,10)
# x.remove(4)
# x.pop(2)
# print(len(x))
# print(5 in x)----for checking the element is present in the list or not


# x=[1,2,3,4,5]
# for i in x:
#     print(i)


# x=[20,10,50,5,1]
# x.sort()---->sort the list in ascending order
# print(x)


# x=[20,10,50,5,1]
# x.sort(reverse=True)---->sort the list in descending order
# print(x)


# x=[20,10,50,5,1]
# x.reverse()
# print(x)

# x=[20,10,50,5,1]
# reverse=x[::-1]--->reverse the list using slicing
# print(reverse)

# x=[20,10,50,5,1]
# copy=x.copy()--->copy the list
# print(copy)

# x=[20,10,50,5,1]
# copy=x[:]--->copy the list using slicing
# print(copy)


# x=[20,10,50,5,1]
# x.clear()----->clear the list
# print(x)


# x=[20,10,50,5,1]
# print(x.count(5))---->count the number of occurrences of an element in the list

# x=[20,10,50,5,1]
# print(x[3])---->accessing the element at index 3

# list1=[1,2,3,4,5]
# list2=[6,7,8,9,10]
# list3 = list1 + list2---->concatenation of two lists
# print(list3)

list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
list1.extend(list2)
print(list1)

# list1=[1,2,3,4,5]
# x=list1*3----->repetition of the list
# print(x)


# list1=[1,2,3,4,5]
# x=list1[::2]----->slicing the list with a step of 2
# print(x)

# list1=[1,2,3,4,5]
# x=list1[1:4]----->slicing the list from index 1 to 3
# print(x)

# list1=[1,2,3,4,5]
# x=all(i>0 for i in list1)---->check if all elements in the list are greater than 0
# print(x)

# list1=[1,2,3,4,5]
# x=all(i<0 for i in list1)---->check if all elements in the list are less than 0
# print(x)


# list1=[1,2,3,4,5]
# x=",".join(str(i) for i in list1)
# print(x)----->join the elements of the list into a string with a comma as a separator


# list1=["hello","world","python"]
# x=",".join(list1)
# print(x)----->join the elements of the list into a string with a comma as a separator

# list1=[1,2,3,4,5]
# x=max(list1)
# print(x)----->find the maximum element in the list


# list1=[1,2,3,4,5]
# x=min(list1)
# print(x)----->find the minimum element in the list

# list1=[1,2,3,4,5]
# x=sum(list1)
# print(x)----->find the sum of all elements in the list

# list1=[1,2,3,4,5]
# total=0
# for i in list1:
#     total=total+i
# print(total)---->find the sum of all elements in the list using a for loop

# list1=[1,2,3,4]
# x=(i**2 for i in list1)
# print(x)---->create a generator expression that generates the squares of the elements in the list

# list1=[1,2,3,4]
# s=[]
# for i in list1:
#     s.append(i**2)
# print(s)---->create a list of squares of the elements in the list using a for loop


# x=[1,2,3,4]
# y=[i for i in x if i%2==0]
# print(y)---->create a list of even numbers from the list using a list comprehension

# x=[1,2,3,4]
# y=[]
# for i in x:
#     if i%2==0:
#         y.append(i)
# print(y)---->create a list of even numbers from the list using a for loop

# x=[1,2,3,4]
# y=[i for i in x if i%2!=0]
# print(y)----->create a list of odd numbers from the list using a list comprehension

# x=[1,2,3,4]
# y=[]
# for i in x:
#     if i%2!=0:
#         y.append(i)
# print(y)----->create a list of odd numbers from the list using a for loop



# x=[1,2,3,4,5,2,4,5]
# s=set()
# duplicates=set()
# for i in x:
#     if i in s:
#         duplicates.add(i)
#     else:
#         s.add(i)
# print(duplicates)--->find the duplicate elements in the list using a set


# for i in range(1,11):
#     if i%2!=0:
#      print(i)


# x = [1, 2, 3, 4, 2, 5, 3]
# unique = set(x)
# print(unique)--->find the unique elements in the list using a set


# x = [1, 2, 3, 4, 2, 5, 3]
# print(set(x))--->find the unique elements in the list using a set

#x = []
# if not x:
#     print("List is empty")
# else:
#     print("List is not empty")--->check if the list is empty or not


# n = 5
# x = [0] * n
# print(x)--->create a list of size n with all elements initialized to 0


# x=([0]*5)
# print(x)

# x = [10, 20, 30, 40]
# x[1], x[3] = x[3], x[1]
# print(x)--->swap the elements at index 1 and index 3 in the list

# x=[1,2,3,4,5]
# print(x[-1])--->accessing the last element of the list using negative indexing

# s = "python"
# chars = list(s)
# print(chars)--->convert a string into a list of characters