file=open("lines.txt","w")
file.write("Flowers look beautiful.\nFlowers are the colourful parts of many plants.\nThey come in different shapes, sizes, and colours.\nFlowers grow on trees, bushes, and even in the grass.\nBees, butterflies, and birds visit them.\nSome flowers are seasonal.\nSome flowers bloom throughout the year.\nRose, jasmine, lotus, marigold, and daisy are some popular flowers.\nFlowers are used for decoration, worship and as gifts.\nI like flowers very much.")
file.close()
file_count=open("lines.txt")
print(file_count.read())
file_count.close()

file_count = open("lines.txt","r")
Counter = 0

Content = file_count.read()
CoList = Content.split("\n")

for i in CoList:
	if i:
		Counter += 1
		
print("This is the number of lines in the file:")
print(Counter)

