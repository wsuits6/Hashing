#importing python hasjing library to perform hashing function
import hashlib

# data to be hashed stored in a var
data = "password123"


#==========
# Encidng the data varibale vlaue by selecting the hash function form the hashlib library
# MD5 Hashing
md5 = hashlib.md5(data.encode()).hexdigest() 

# SHA1 Hashing
sha1 = hashlib.sha1(data.encode()).hexdigest()  

#SHA256
sha256 = hashlib.sha256(data.encode()).hexdigest() 

#SHA512 
sha512 = hashlib.sha512(data.encode()).hexdigest()


# OUTPUT hash values
print(f"MD5:          {md5}")
print(f"SHA1:        {sha1}")
print(f"SHA256:    {sha256}")
print(f"SHA512:    {sha512}")


# hashing a File (this  can be used in malware Analysis and FIle integrity chekcing)
def hash_file(filepath, algo="sha256"): # selecting param for file name and Algorithm to use for hashing
    # Creating a hashing object
    h = hashlib.new(algo)

    # Opening the file to be hashed in Binary mode 
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""): # iterating through the chunk to read binray vlaues and hash
            h.update(chunk)
    return h.hexdigest() # return the Hex Digest
    

print("Hashed File Value")
print(hash_file("./test.txt"))