# student={
#     "name":"Rutuja Ghodake",
#     "marks":{
#         "math":23,
#         "it":45,
#         "cs":67
#     }
# }
# print(student ["marks"]["math"])

# print(student.keys())
# print(student.values())
# pairs=list(student.items())
# print(pairs[0])

# Store the following word meanings in a python  dictionary
# 1 table:"a piece of furniture:,"list of facts and figure"
# 2 cat:"a samll animal"

# dict={
#     "cat":"a samll animal",
#     "table":["a.piece of furniture","list of facts and fingure"]
             
# }
# print(dict)

# WAP  to enter  marks of 3 subject from the user  and store the dictionary. Start with empty dictonary and add one by one . Use subject name  as key and marks  as value.
marks={}
x=int(input("Enter Your Math Marks..."))
marks.update({"math":x})
y=int(input("Enter Your Physics Marks.."))
marks.update({"phy":y})
z=int(input("Enter You CS Marks..."))
marks.update({"cs":z})
print(marks)