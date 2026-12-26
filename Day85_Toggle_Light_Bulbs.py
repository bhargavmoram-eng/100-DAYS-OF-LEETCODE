class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        # Track the on/off state of bulbs 1 to 100 (all initially False/off)
        is_on = [False] * 101
        
        # Toggle each bulb specified in the input array
        for bulb in bulbs:
            is_on[bulb] = not is_on[bulb]
            
        # Collect all bulbs that are on in ascending order
        return [i for i in range(1, 101) if is_on[i]]
