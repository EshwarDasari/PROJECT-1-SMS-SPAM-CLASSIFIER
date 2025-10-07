string = "ABCDCDC"  #Defining a string
substring = "CDC"   #Defining a substring
if substring in string:     #substring string lo unte remaining code run avthadi
    
    for i in range(len(string)):    #count kosam... str length batti.. i value increase avthu untadhi
        if string[i:i+3] == substring:  # i value ni manam index laga use cheyochu
            print(i)                      #string slicing vadi index value kante 3 increase chestham
                                        # appudu ey ey index lo repeat avthundho chepthundi
else:
    print("ledhu ra howle")
    exit()