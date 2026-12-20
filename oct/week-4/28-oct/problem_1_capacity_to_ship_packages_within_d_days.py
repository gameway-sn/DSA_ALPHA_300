class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def shipment(weights, capacity):
            required_days = 1
            current_load = 0

            for w in weights:
                if current_load + w > capacity:
                    required_days += 1
                    current_load = w
                else:
                    current_load += w

            return required_days

        l = max(weights)
        h = sum(weights)

        while l < h:
            m = (l + h) // 2
            capacity = m
            required_days = shipment(weights, capacity)

            if required_days <= days:
                h = m
            else:
                l = m + 1

        return l
