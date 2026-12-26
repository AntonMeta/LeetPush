class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ons = set()
        for bulb in bulbs:
            if bulb in ons:
                ons.remove(bulb)
            else:
                ons.add(bulb)
        return sorted(ons)