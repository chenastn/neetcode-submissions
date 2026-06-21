class Solution:
    def candy(self, ratings: List[int]) -> int:
        '''
        notes:
        weird problem lol, we start by looking at the ratings array
        if a child has a rating strictly higher than its neighbors, then that child must have more candy than its neighbors
        we want to mimimize the amount of candy given out to the children, each child must get >= 1 candy

        examples:
        ratings: [2, 3, 4, 5] --> here we read from left to right giving us a good case brute force scenario
        candy:   [1, 2, 3, 4], total = 10 candy

        ratings: [5, 4, 3, 2] --> here we read from left to right giving us a bad case brute force scenario
        candy:   [4, 3, 2, 1], total = 10 candy

        worked out example:
        ratings:         [5, 4, 3, 5, 6, 2]
        first for:       [1, 1, 1, 2, 3, 1]
        second for:      [3, 2, 1, 2, 3, 1]
        resulting candy: [3, 2, 1, 2, 3, 1], total = 12 candy
        '''
        candies = [1] * len(ratings)

        for i in range(1, len(ratings)):
            if ratings[i - 1] < ratings[i]:
                candies[i] = candies[i - 1] + 1

        for i in range(len(ratings) - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)