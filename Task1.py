#dictionary
my_dict={'Pranav':89,'Vinit':90,'Alice':77,'John':95}
name=input("Enter student's name: ")
if name in my_dict:
  print(name,"'s marks:",my_dict[name])
else:
  print("Student not found")
