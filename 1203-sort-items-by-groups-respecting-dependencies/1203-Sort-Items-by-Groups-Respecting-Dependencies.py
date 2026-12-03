from graphlib import TopologicalSorter, CycleError

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_deps = {i: beforeItems[i] for i in range(n)}

        group_deps = {g: set() for g in range(m)}
        for i in range(n):
            for j in beforeItems[i]:
                if group[i] != group[j]:
                    group_deps[group[i]].add(group[j])

        try:
            item_order = list(TopologicalSorter(item_deps).static_order())
            group_order = list(TopologicalSorter(group_deps).static_order())
        except CycleError:
            return []

        items_in_group = {g: [] for g in range(m)}
        for i in item_order:
            items_in_group[group[i]].append(i)

        return [i for g in group_order for i in items_in_group[g]]