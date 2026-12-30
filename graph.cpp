#include <algorithm>
#include <iostream>
#include <random>
#include <set>
#include <vector>
using namespace std;

const int N = 10000;
const int M = 50000;
using Graph = vector<vector<int>>;

Graph build(int size, int hubs) {
    Graph graph(N);
    set<pair<int, int>> edges;
    mt19937 random(2026);

    auto add = [&](int a, int b) {
        if (a == b || !edges.emplace(a, b).second) return;
        graph[a].push_back(b);
        graph[b].push_back(a);
    };

    for (int i = hubs; hubs > 0 && i < N; i++)
        add(i, i % hubs);

    while (edges.size() < M) {
        int a = random() % N;
        int b = random() % N;
        if (size > 0) b = a / size * size + b % size;
        add(a, b);
    }
    return graph;
}

void analyze(const Graph& graph, int removed) {
    vector<bool> blocked(N), seen(N);
    for (int i = 0; i < removed; i++) {
        int best = -1;
        for (int v = 0; v < N; v++) {
            if (blocked[v]) continue;
            if (best == -1 || graph[v].size() > graph[best].size()) best = v;
        }
        blocked[best] = true;
    }

    int components = 0, largest = 0, diameter = 0;
    int from = 0, to = 0, good = 0;
    vector<int> dist(N), queue(N);

    for (int start = 0; start < N; start++) {
        if (blocked[start]) continue;
        if (!seen[start]) components++;
        fill(dist.begin(), dist.end(), -1);
        dist[start] = 0;
        queue[0] = start;
        int count = 1;

        for (int i = 0; i < count; i++) {
            int v = queue[i];
            seen[v] = true;
            for (int u : graph[v]) {
                if (blocked[u] || dist[u] != -1) continue;
                dist[u] = dist[v] + 1;
                queue[count++] = u;
                if (dist[u] <= 6) good++;
                if (dist[u] > diameter) {
                    diameter = dist[u];
                    from = start;
                    to = u;
                }
            }
        }
        largest = max(largest, count);
    }
    cout << components << ' ' << largest << ' ' << diameter << ' '
         << from << ' ' << to << ' ' << good << endl;
}

int main() {
    cout << "size hubs removed components largest diameter from to pairs" << endl;
    vector<pair<int, int>> models = {{500, 2}, {250, 2}, {500, 4}, {0, 0}};
    for (auto [size, hubs] : models) {
        Graph graph = build(size, hubs);
        for (int removed : {0, 2}) {
            cout << size << ' ' << hubs << ' ' << removed << ' ';
            analyze(graph, removed);
        }
    }
}
