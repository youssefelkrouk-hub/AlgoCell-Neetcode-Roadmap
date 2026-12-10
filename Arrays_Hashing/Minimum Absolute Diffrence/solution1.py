class Solution(object):
    def minimumAbsDifference(self, arr):
        
        # brute force aproach :
        
        hashtable={}

        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                currentdiff=abs(arr[j]-arr[i])
                if currentdiff in hashtable:
                    hashtable[currentdiff].append([min(arr[i],arr[j]),max(arr[i],arr[j])])
                else:
                    hashtable[currentdiff]=[[min(arr[i],arr[j]),max(arr[i],arr[j])]]
                
        # smallestdiff = min(hashtable)  finds the smallest key. 

        smallestdiff=float('inf')

        for key in hashtable:
            smallestdiff=min(key,smallestdiff)

        return sorted(hashtable[smallestdiff])
    