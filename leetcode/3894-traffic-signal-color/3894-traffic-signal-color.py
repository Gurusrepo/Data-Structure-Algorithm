class Solution(object):
    def trafficSignal(self, timer):
        if timer == 0 :
            return "Green"
        elif 30 < timer <= 90 :
            return "Red"
        elif timer == 30 :
            return "Orange"
        else:
            return "Invalid"
        
        