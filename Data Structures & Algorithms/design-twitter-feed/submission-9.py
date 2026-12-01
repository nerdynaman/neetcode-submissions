class Twitter:

    def __init__(self):
        self.followList = {}
        self.timestamp = 0
        self.postsPerUser = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.postsPerUser:
            self.postsPerUser[userId] = []
        
        # heapq.heappush(self.postsPerUser[userId], (-self.timestamp, tweetId))
        self.postsPerUser[userId].append((self.timestamp, tweetId))
        self.timestamp += 1
        
    def getNewsFeed(self, userId: int) -> List[int]:

        followersList = self.followList.get(userId, set())
        followersList.add(userId)
        heap = []

        followerPtr = {}
        count = 0
        for i in followersList:
            if self.postsPerUser.get(i, None):
                followerPtr[i] = len(self.postsPerUser[i]) - 1
                heapq.heappush(heap, (-self.postsPerUser[i][-1][0], self.postsPerUser[i][-1][1], i))
                count += 1
        
        result = []
        while len(result) < 10 and heap:
            recentTweet = heapq.heappop(heap)
            recentTweetUserId = recentTweet[2]
            followerPtr[recentTweetUserId] -= 1
            result.append(recentTweet[1])
            count += 1

            if followerPtr[recentTweetUserId] >= 0:
                element = (
                    -self.postsPerUser[recentTweetUserId][followerPtr[recentTweetUserId]][0],
                    self.postsPerUser[recentTweetUserId][followerPtr[recentTweetUserId]][1],
                    recentTweetUserId
                    )
                heapq.heappush(heap, element)
        
        # while len(result) < 10 and heap:
        #     result.append(heapq.heappop(heap)[1])

        return result


        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followList:
            self.followList[followerId].add(followeeId)
        else:
            self.followList[followerId] = {followeeId}
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in  self.followList[followerId]:
            self.followList[followerId].remove(followeeId)