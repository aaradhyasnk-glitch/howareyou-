student_info = {"id1": {"name":"Loki", "class":"VII",                   "subject":"English , Math , Science "},
                 "id2": {"name":"Wanda", "class":"VII", "subject":"History, Math , Geography "},
                 "id3": {"name":"Thor", "class":"VII", "subject":"Science, English , Maths "},
                 "id4": {"name":"Victor", "class":"VII", "subject":"Coding , Science , Math "},
                 }


print ("ORIGINAL student data : ", )
print ("\n",student_info)

print (" ")
print ("Details of id1 : ")
print (student_info.get("id1","NOT FOUND!"))

print  ("Details of id5 : ")
print (student_info.get("id5", "NOT FOUND"))

student_info ["id5"]={"name":"Peter", "class":"VII", "subject":"Science , English , Math "}

print ("")
print ("After adding id5 : ")
print (student_info)

student_info["id2"]["subject"]="english, math , coding "
 
print ("")
print ("After updating id2 subject : ")
print (student_info["id2"])

cleaned_data = {}
seen_record = []

for student_id,details in student_info.items():
    unique_key = (details ["name"],details ["class"],details ["subject"])

    if unique_key not in seen_record : 
        seen_record.append(unique_key)
        cleaned_data[student_id]= details

print ("\nAfter removing DUPLICATES : ")
print (student_info)

removed_student = student_info.pop("id4", "Student not found!")

print ("Removed Student info : ")
print (removed_student)
print ("\nTOTAL STUDENT RECORD LEFT : ", len(student_info))


print ("\n==== FINAL STUDENT RECORDS ====")
print ()
for student_id,details in student_info.items() : 
    print (student_id ," : " , details )

print ("=================================")

    







