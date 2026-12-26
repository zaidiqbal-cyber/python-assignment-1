#Take an email address as input and print the username 
#(before @ ) and the domain (after @ ). Do not use split() ; use find() and slicing.
#Input: wajih@systemsltd.com
#Output: Username: wajih, Domain: systemsltd.com

email="zaidiqbal@gmail.com"
userName=email[0:9]
domain=email[9:19]
print('the username is:',userName,"the domain is ",domain)

