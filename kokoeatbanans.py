def koko_bananas(piles,h):  #"koko eating bananas minimum speed finding" using "Binary Search"
    low=1                      #minimum eating speed
    high=max(piles)            #maximum eating speed
    ans=-1                   #store minimum valid speed
    while low<=high:           #binary search loop
        mid=(low+high)//2      #middle speed
        hours=0                #store total hours needed
        for pile in piles:     #check every pile
            hours+=pile//mid   #hours needed at speed mid
            if pile%mid!=0:    #if not exactly divisible
                hours+=1       #add one more hour
        if hours<=h:           #if Koko can finish in h hours
            ans=mid            #store this speed
            high=mid-1         #try smaller speed
        else:                  #if hours more than h
            low=mid+1          #increase speed
    return ans                 #return minimum speed
piles=[3,6,7,11]               #banana piles
h=8                            #hours given
print(koko_bananas(piles,h))   #print minimum speed

