class Solution(object):
    def corpFlightBookings(self, bookings, n):
        arr=[0]*(n+1)

        for i in bookings:
            first=i[0]
            second=i[1]
            third=i[2]

            arr[first - 1] += third
            arr[second] -= third

        answer = [0] * n
        current = 0

        for i in range(n):
            current += arr[i]
            answer[i] = current

        return answer
        
        