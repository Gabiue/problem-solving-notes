# 2469. Convert the Temperature (Easy)
# https://leetcode.com/problems/convert-the-temperature/
# Given a temperature in Celsius.
# Return [Kelvin, Fahrenheit], where K = C + 273.15 and F = C * 1.80 + 32.

class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        return [celsius + 273.15, celsius * 1.8 + 32]
