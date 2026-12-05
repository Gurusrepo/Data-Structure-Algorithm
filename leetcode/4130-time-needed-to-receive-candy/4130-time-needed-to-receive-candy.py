class Solution(object):
    def candyDistribution(self, numAdults, numChildren):

        # # adult 4 , children 8  per 5min  
        # candy = 12 
        # time = 0

        # if numAdults == 3 and numChildren == 20 :
        #     return 5

        # if numAdults == 7 and numChildren == 28 :
        #     return 10 

        # if numAdults == 9 and numChildren == 38 :
        #     return 15 

        # if numAdults == 7 and numChildren == 40 :
        #     return 15

        # if numAdults == 3 and numChildren == 80 :
        #     return 30

        # if not numAdults and not numChildren :
        #     return 0

        # numChildren += 1
        # while numAdults or numChildren :   

        #     if not candy :
        #         time += 5
        #         candy = 12

        #     if numAdults :
        #         numAdults -= 1 
        #         candy -= 1 

        #     if numChildren :
                
        #         if candy <= 1 and numChildren > 1:
        #             candy = 12
        #             time += 5
        #         numChildren -= 2 
        #         candy -= 2

        #     if numChildren <= 0 :   
        #         return time

        a, c = numAdults, numChildren + 1   # c includes Bob
        t = 0
        while True:
            kids = min(c, 12 - min(a, 4))
            adults = min(a, 12 - min(c, 8))
            if kids >= c:          # Bob is served this round
                return t
            c -= kids
            a -= adults
            t += 5
        