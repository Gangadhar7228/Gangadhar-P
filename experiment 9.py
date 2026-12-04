source_file="source.txt"
copy_file="copy txt"

#A.create,write and append
content=input("enter a text to write in this file:")
with open(source_file,"w",encoding="utf-8")as file:
    file.write(content + "\n")

with open(source_file,"r",encoding="utf-8")as file:
     data=file.read()
print("\n complete file contents:\n"+data)
print("characters:",len(data))
print("words:",len(data.split()))
print("lines:",len(data.splitlines()))

#B.different reading operations
with open(source_file,"r",encoding="utf-8")as file:
    print("\n using read():")
    print(file.read())
    
with open(source_file,"r",encoding="utf-8")as file:
    print("using read line():",file.readline().rstrip())
    
with open(source_file,"r",encoding="utf-8")as file:
    lines=file.readlines()
    print("using readlines():",lines)
    print("lines with line  numbers:")
    for numbers,line in enumerate(lines,start=1):
        print(f"{numbers}: {line.rstrip()}")
        
#C.copy and verify
with open(source_file,"r",encoding="utf-8")as src:
    source_data=src.read()
with open(copy_file,"w",encoding="utf-8")as dst:
    dst.write(source_data)
    
with open(copy_file,"r",encoding="utf-8")as file:
    copied_data=file.read()
    
print("\n copy verified:",source_data=copied_data)
print("source contents:\n",source_data,sep=" ")
print("copied contents:\n",copied_data,sep=" ")
print("source file size:",os.path.getsize(source_file),"bytes")
print("copy file size:",os.path.getsize(copy_file),"bytes")





































































































































































































