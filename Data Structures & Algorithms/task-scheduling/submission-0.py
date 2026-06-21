class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
        notes:
        flow:
        1. initialize cpu_time, task counts, populate max heap using these negative of these counts, and queue of task counts and idle time
        2. while maxheap or queue is nonempty:
            3. increment cpu_time
            4. if maxheap:
                5. pop and get most frequent task count, we can also process that its used and increment its value
                6. if our count most frequent task count is nonzero, we can append it to the queue with its idle time being cpu_time + n
            7. if queue and the first item in our queue's idle time is equal to the cpu_time:
                8. we pop the value and add it back to our maxheap
        9. return cpu_time

        edge cases:
        1. empty tasks input -> 0 out
        2. n = 0 -> output is length of tasks
        3. if we reach the end of our tasks array, idle is not needed at end of sequence

        structures needed:
        1. frequency heap, use negative values since python only has min heap
        2. queue for processing cooldown times
        3. formula: curr_cpu_interval - last_seen > n
        """
        if len(tasks) == 0: return 0
        if n == 0: return len(tasks)

        cpu_time = 0
        counts = Counter(tasks)
        maxHeap = [-count for count in counts.values()]
        heapq.heapify(maxHeap)
        queue = deque()

        while maxHeap or queue:
            cpu_time += 1
            if maxHeap:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    queue.append([count, cpu_time + n])
            if queue and queue[0][1] == cpu_time:
                heapq.heappush(maxHeap, queue.popleft()[0])
    
        return cpu_time