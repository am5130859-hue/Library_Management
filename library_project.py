library=[]
wishlist=[]
library.append(input("Enter name a book you own :"))
test=(input("Enter name a another book you own :"))
if test :
    library.append(test)
print("your library:",library)
wishlist.append(input("Enter name a book you wish to have :"))
test1=(input("Enter name a another book you wish to have :"))
if test1 :
    wishlist.append(test1)
print("Your wish list ",wishlist)
test2=input("Enter name a book from your wishlist that you have :")
if test2 in wishlist :
  if test2 :
    wishlist.remove(test2)
    library.append(test2)
    print("Updated library",library)
    print("Updated wishlist",wishlist)
else :
   print("this book isnot in wishlist")
test3=input("Enter name a book from your library you wish to donate")
if test3 in library :
  if test3 :
    library.remove(test3)
    print("Final library after donation",library)
else :
   print("this book isnot in library")                                        
print("Final library :",library)