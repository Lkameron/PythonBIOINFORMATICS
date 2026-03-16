"""
# Exam 03

Today, we will compute various properties of k-mers in a DNA sequence, notably using De Brujin graphs: https://en.wikipedia.org/wiki/De_Bruijn_graph

(additional information, not required for the exam: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5531759/)
"""

def compute_properties(dna_adj_file: str ="./data/dna_adj.csv") -> (int, int, int):
    """Question 1

        Using pandas, load the content of dna_adj_file, and output the following:
        - number of elements equal to 0
        - the 98th percentile of values in the matrix
        - the sum of rows with a sequence starting with 'TT'
    """
    # Complete the function body below to answer question 1
    
    return

class GraphChecker:
    """Question 2a

        You are asked to write a graph checker class. Write a python class that has the following characteristics:
        - it has an `__init__()` method
        - the aforementioned method takes a networkx graph as an argument, and keeps it as a data attribute when creating an instance
        - it has a `check()` method
        - this methods returns false if the passed graph has no node, and true if it has at least one node.
    """
    ## Write your class below

## The code in this function should run, assuming you wrote the class above properly, and named it GraphChecker
def test_gc():
    import networkx as nx
    g = nx.Graph()

    gc = GraphChecker(g)
    if gc.check():
        print("This graph has nodes!")
    else:
        print("Warning! This graph has no nodes!")

## Question 2b
## Create a new `check_error()` method in your class, that raises an error if the graph is empty.
##  Write code below to create a new instance of your graph checker class, test the graph `g` with the new `check_error()` method, catches the error, print the number of nodes in the graph, then re-raises the error.

def create_db_graph(k=3) -> nx.DiGraph:
    """Question 3a

        Create and return a De Brujin graph for DNA sequences of length 3. The graph should have the following properties:
        - each node correspond to a 3-letter long sequence (e.g. ATT, TTC, CTG)
        - there should be an edge from one node to another if the initial node's last two letters match the final node's first two letters. (e.g., there is an edge from TTA to TAC, but not from TTA to TTC)
        - here are some examples of edges that should be present, if we consider the sequence 'TTACACAGCTTAG'
            - TTA -> TAC
            - ACA -> CAC
            - CAC -> ACA
            - CAG -> AGC
            - AGC -> GCT
            - GCT -> CTT
            - CTT -> TTA
            - TTA -> TAG
        - the graph should have **EVERY** possible edge, for any valid DNA sequence (not just the one for a given sequence, like the example above)
        - only the letters A, T, G, C need be considered
        Output: an object that can be used as a De Brujin graph (e.g., a networkx digraph), with the right network nodes and topology.
    """
    # Complete the function body below to answer question 2
    
    return

def max_edge_count(g: nx.DiGraph, dna_file="./data/dna.txt") -> (int, (str, str)):
    """Question 3b

        Using the content from dna_file, and the previously created De Brujin graph, count the number of 3-mers in each sequence, as well as the number of transitions between them.
        What edge has the highest count? Return the starting and final node, as well as the count associated with that edge.
        Example output: `count=5 nodes=('GCT', 'CTA')`
    """
    # Complete the function body below to answer question 3
    
    return 

def find_dbg_max_k(penguinpox_file="./data/penguinpox.fasta") -> (int, (str, str), int):
    """Question 4 (hardest question, try last!)

        Find the largest value k of the De Brujin graph where at least one edge has a value greater than one (e.g., you observe the same transition more than once), using the penguinpox genome stored in `./data/penguinpox.fasta`

        return k, and as in Q2b, return the edge count, and connecting nodes
        Example output: (13, ('GCTG', 'CTGA'), 2)
    """
    # Complete the function body below to answer question 4
    
    return


if __name__ == '__main__':
    print(compute_properties(dna_adj_file="./data/dna_adj.csv"))
    test_gc()
    g = create_db_graph(k=3)
    print(max_edge_count(g, dna_file="./data/dna.txt"))
    print(find_dbg_max_k(penguinpox_file="./data/penguinpox.fasta"))
