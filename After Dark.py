file_read=open('Harry Kane.txt', 'r')
print(file_read.read())
file_read.close

file_write=open('Harry Kane.txt', 'w')
file_write.write("HARRY KANE HAS REACHED, A DOMAIN OF HIS OWN!!!!!!!!!!")
file_write.write("THIS MAN, ONE MAN, SOMETHING ENGLAND CAN NEVER RETURN!!!!")
file_write.close

file_append=open('Harry Kane.txt', 'a')
file_append.write(" FORGET SHEARER, FORGET ROONEY, FORGET BECKHAM, FORGET LAMPARD, FORGET OWEN, FORGET GERRARD, THIS MAN IS GENUINELY DIFFERENT!!!!!!!!")
file_append.close