# Heap / Priority Queue

Code: [heapify.cpp](heapify.cpp), [heapSort.cpp](heapSort.cpp), [custom_priority_queue.cpp](custom_priority_queue.cpp).

## Contents
1. [HeapSort](#heapsort)
1. [Custom Priority Queue](#custom_priority_queue)

## HeapSort<a name="heapsort"></a>
1. 0th index = top element of heap.
2. for ith index: children = `2*i+1,2*i+2`
    1. 
    ```cpp
    /* 
    sample vec: [[1,3],[2,5],[3,7],[4,9],[4,11]]
    initial heap-structure:
           1,3(0)
      2,5(1)    3,7(2)
    4,9(3) 4,1(4)
    */
    ```
3. Heapify:
    1. For the given node `parent`, convert the heap-subtree below this `parent` node such that it obeys the heap's ordering constraints.
    2. For instance: 
        1. <u>Ordering Constraints:</u> a parent node should be `<=` both its child nodes, if a **heap is a min-heap**.
    3. Sample code:
    ```cpp
    bool comparator(vector<int> v1, vector<int> v2){
        // return true if v1 should be placed before v2 in ordering
        double a1 = v1[0], b1 = v1[1], a2 = v2[0], b2 = v2[1];
        return (a1/b1 < a2/b2);
    }
    void heapify(vector<vector<int>> &vec, bool (*comparator)(vector<int>, vector<int>), int parent, int heap_size){
        // start ordering children nodes w.r.t. their parents, from the node `parent`
        int left = parent*2+1, right = parent*2+2;
        int smallest = parent;
        if(left < heap_size && !comparator(vec[parent], vec[left])){
            // parent should come after left in the ordering
            smallest = left;
        }
        if(right < heap_size && !comparator(vec[smallest], vec[right])) smallest = right;
        if(smallest != parent){
            // swap parent with the smallest
            // here smallest means that vec[smallest][0]/vec[smallest][1] is the smallest of (parent,left,right)
            int c = vec[smallest][0];
            vec[smallest][0]; = vec[parent][0];
            vec[parent][0] = c;

            c = vec[smallest][1];
            vec[smallest][1]; = vec[parent][1];
            vec[parent][1] = c;

            heapify(vec, comparator, smallest, heap_size);
        }
    }
    /*
    Heap Constraints:
    each parent node will have the a/b ratio less than either of its children
    */
    ```
    4. To construct the heap, we need to call this function only once, at the root node(`parent=0`).
4. HeapSort Main algorithm:
    1. Initialize `heap_size=n`
    2. For all parent nodes, starting from the last parent = `(n/2)` till `0`:
        1. Run heapify from the last parent node, i.e. the `(n/2)'th` node.
        2. Swap the root with the valid last element[`(heap_size-1)'th`] element. 
        3. Decrease the size by 1, i.e. `heap_size--`.

## Custom Priority Queue<a name="custom_priority_queue"></a>

### Constructor

### Operator Function
1. [From documentation:](https://cplusplus.com/reference/queue/priority_queue/) The expression `comp(a,b)`, where `comp` is an object of this type and `a` and `b` are elements in the container, shall return true if `a` is considered to go before `b` in the strict weak ordering the function defines.
    1. **Note:** Priority queues are a type of container adaptors, specifically designed such that its *first element is always the greatest of the elements* it contains, according to some strict weak ordering criterion.
    2. Lambda Function as comparator:
        ```cpp
        auto comp = [](int a, int b){return a > b;};
        priority_queue<int,vector<int>,decltype(comp)> pq(comp);
        ```
    3. if `a > b` then `a` will be placed before, hence the greatest(top) element of the heap will be the one placed last, i.e. the smallest one. Hence this is a min-heap.
    **Note:** The same lambda function for `sort` would return the array sorted in non-increasing order.

### Less Than override

### Greater than override
