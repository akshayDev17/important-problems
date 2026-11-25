#include<bits/stdc++.h>

using namespace std;

class Data{
public:
	int count;
	char c;
};

class Compare{
public:
	/*
	comp(a, b) = true  →  a has LOWER priority than b.
	The top is the element nothing beats.

	a.count < b.count  →  bigger count wins  →  max-heap
	a.count > b.count  →  smaller count wins →  min-heap
	*/

	/*
	`&` (reference) is an alias. 
	`a` is the caller's object under another name, so nothing gets copied. 
		That matters because the heap calls the comparator about log n times on every push and pop.
	`const` promises the function won't change it. 
		A comparator should only look at the elements, never change them. 
		const also lets you pass temporaries and const objects.
	`Data const&` and `const Data&` mean exactly the same thing. 
		const applies to whatever is next to it, and both orders attach it to Data. 
	
	So Data const& is the usual way to say "give me read-only access without copying." 
	It's the default choice for passing any non-trivial type into a function.


	*/
	bool operator() (Data const& a, Data const& b) const {
		return a.count < b.count;
	}

	// bool          operator()          (Data const& a, Data const& b)
	// ^return type  ^function name      ^parameter list

	// bool operator()(...)	obj(a, b), so the object can be called like a function
	// similar to greater<int>() and lesser<int()>

};

// hence the Data object with max. count value
// will be placed at the top of the heap

int main(){
	priority_queue<Data, vector<Data>, Compare> max_heap;

	/* 
	   priority_queue<Data, vector<Data>, Compare>
	                  ^type  ^type        ^type
	   Template arguments in <...> are types, and a function isn't a type. 
	   Inside, the priority queue does roughly this:
	   Compare comp;              // make an instance of the type you gave
	   if (comp(a, b)) { ... }    // call it whenever it needs to order two elements
	*/

}

// priority queue by default is a max heap
/*
priority_queue::emplace() in C++ STL – This 
function is used to insert a new element into 
the priority queue container, the new element 
is added to the top of the priority queue.

priority_queue value_type in C++ STL– Represents 
the type of object stored as an element in a 
priority_queue. It acts as a synonym for 
the template parameter.*/