import re
data = """
Hello,  
You can contact me at john.doe@example.com.  
Also reach out to support@mycompany.org or sales@business.com for queries.  
Thank you.
"""
p = r"\w+\.?\w+@\w+\.(?:com|org|in)"
m = re.findall(p,data)

for i in m :
    if i.endswith("com"):
        print(i)
        print("this is commercial website")
    elif i.endswith("org") :
        print(i)
        print("this is government website ")