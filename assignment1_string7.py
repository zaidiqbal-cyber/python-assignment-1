#Given msg = " I love Java. Java is great! " , remove the extra spaces at both ends and replace every Java with Python
msg='\' I love Java.Java is great! \' '
msgs=msg.replace('\' ','\'')
msges=msgs.replace(' \'','\'')
message=msges.replace("Java","python")
print(message) 
