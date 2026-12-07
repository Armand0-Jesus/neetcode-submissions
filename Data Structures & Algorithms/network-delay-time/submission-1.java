class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {
        List<int[]>[] graph = new ArrayList[n + 1];
        PriorityQueue<int[]> minHeap = new PriorityQueue<>(Comparator.comparingInt(a -> a[1]));
        boolean[] visited = new boolean[n + 1];

        for (int i = 1; i <= n; i++) {
            graph[i] = new ArrayList<>();
        }

        for (int[] edge : times) {
            graph[edge[0]].add(new int[]{edge[1], edge[2]});
        }

        int delay = 0;
        minHeap.offer(new int[]{k, 0});

        while (!minHeap.isEmpty()) {
            int[] current = minHeap.poll();
            int node = current[0];
            int distance = current[1];

            if (visited[node]) {
                continue;
            }

            visited[node] = true;
            delay = distance;
            n--;

            for (int[] neighbor : graph[node]) {
                if (!visited[neighbor[0]]) {
                    minHeap.offer(new int[]{neighbor[0], distance + neighbor[1]});
                }
            }
        }

        return n == 0 ? delay : -1;
    }
}
