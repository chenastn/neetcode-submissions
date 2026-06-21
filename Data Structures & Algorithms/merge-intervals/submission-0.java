class Solution {
    public int[][] merge(int[][] intervals) {
        /**
        notes:
        we can first sort the intervals by their start value, then iterate through
        checking if our current end value is less than our next start value, in this case we can merge them
        */
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        List<int[]> r = new LinkedList<>();

        r.add(intervals[0]);

        for (int[] interval : intervals) {
            int start = interval[0];
            int end = interval[1];
            int upperbound = r.get(r.size() - 1)[1];

            if (start <= upperbound) {
                r.get(r.size() - 1)[1] = Math.max(upperbound, end);
            } else {
                r.add(new int[]{start, end});
            }
        }

        return r.toArray(new int[r.size()][]);
    }
}
