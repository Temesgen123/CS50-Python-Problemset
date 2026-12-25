# File Extension Identifying Program

def main():
    filename = input("Enter file name. ").strip().lower() 
    position = filename.find(".")   
    if position != -1:           
        name, extension = filename.rsplit(".", 1) 
        if extension == "gif":
                   print(f"image/{extension}")
        elif extension == "jpg":
                   print(f"image/jpeg", end="")
        elif extension == "jpeg":
                       print(f"image/{extension}")
        elif extension == "png":
                       print(f"image/{extension}")
        elif extension == "pdf":
                       print(f"application/{extension}")
        elif extension == "txt":
                       print(f"text/plain", end="")
        elif extension == "zip":
         print(f"application/{extension}") 
        else:
         print("application/octet-stream")    
    else:
     print("application/octet-stream")    
    
main()
