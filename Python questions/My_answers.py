
import pandas as pd 
def compute_properties(dna_adj_file: str ="./data/dna_adj.csv") -> tuple[int, float, int]:
    """Question 1

        Using pandas, load the content of dna_adj_file, and output the following:
        - number of elements equal to 0
        - the 98th percentile of values in the matrix
        - the sum of rows with a sequence starting with 'TT'

        Parameters
        ----------
        dna_adj_file : str, optional
        Path to the CSV file containing the DNA adj matrix.
        default: "./data/dna_adj.csv"

        Returns 
        -------
        tuple[int, float, int]
        A tuple containing the number of zeros, the 98th percentile, and the sum of
        rows with a sequence starting with 'TT', in that order.

        Notes
        -----
        the function assumes:
        - the csv file is a square matrix. 
        - the row names that are stored in the first column (index column)
        - the column names are kmer labels 
        - the values are numeric 

    """
    # Complete the function body below to answer question 1
    #loading the csv file as pandas dataframe
    df = pd.read_csv(dna_adj_file, index_col=0)

    # counting how many elements are exactly equal to 0 
    zero_count = (df == 0).sum().sum()

    # computing the 98th percentile across all values 
    percentile_98 = df.values.flatten()
    percentile_98 = pd.Series(percentile_98).quantile(0.98)

    # selecting all rows whose index starts with 'TT' and adding them all together
    tt_rows_sum = df[df.index.str.startswith('TT')].sum().sum()

    # returning all values as a tuple
    return zero_count, percentile_98, tt_rows_sum

import networkx as nx

class GraphChecker:
    """Question 2a

        You are asked to write a graph checker class. Write a python class that has the following characteristics:
        - it has an `__init__()` method
        - the aforementioned method takes a networkx graph as an argument, and keeps it as a data attribute when creating an instance
        - it has a `check()` method
        - this methods returns false if the passed graph has no node, and true if it has at least one node.

        Attributes 
        ----------
        graph : networkx.Graph
        The graph to be checked.

        Methods
        -------
        check () -> bool
        returns False if the graph has no nodes, and True if it has at least one node.
    """
    ## Write your class below
# initialises the class with a NetworkX graph, and stores it as a data attribute
    def __init__(self, graph: nx.Graph):
        self.graph = graph

    def check(self) -> bool:
        # this checks if the graph has at least one node and returns True if there is one 
        return len(self.graph.nodes()) > 0

    def check_error(self) -> bool:
        # this will raise an error if the graph has no nodes 
        if self.graph.number_of_nodes() == 0:
            raise ValueError("The graph is empty!")
        return True

def test_gc():
    # testing the Graph Cecker class with an empty graph 
    g = nx.Graph()
    gc = GraphChecker(g)

    if gc.check():
        print("This grapg has nodes!")
    else: 
        print("Warning! This graph has no nodes!")

## Question 2b
## Create a new `check_error()` method in your class, that raises an error if the graph is empty.
##  Write code below to create a new instance of your graph checker class, test the graph `g` with the new `check_error()` method, catches the error, print the number of nodes in the graph, then re-raises the error.
import itertools       

def create_db_graph(k: int = 3) -> nx.DiGraph:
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
    graph = nx.DiGraph()
    alphabet = ['A', 'T', 'G', 'C']

    # generating all possible 3-letter combinations of A, T, G, C
    kmers = ["".join(kmer) for kmer in itertools.product(alphabet, repeat=k)]

    # adding all kmers as nodes 
    graph.add_nodes_from(kmers)

    # adding directed edges where suffix of source matches prefix of target
    for source in kmers:
        for target in kmers:
            if source [1:] == target [:-1]:  # check if last 2 letters of source match first 2 letters of target
                graph.add_edge(source, target)

    return graph

from collections import Counter
def max_edge_count(g: nx.DiGraph, dna_file: str ="./dna.txt") -> tuple[int, tuple[str, str]]:
    """Question 3b

        Using the content from dna_file, and the previously created De Brujin graph, count the number of 3-mers in each sequence, as well as the number of transitions between them.
        What edge has the highest count? Return the starting and final node, as well as the count associated with that edge.
        Example output: `count=5 nodes=('GCT', 'CTA')`

        Notes:
        ------
        this function assumes:
        - that each non-empty line in the dna_file corresponds to a DNA sequence
        - that the sequences only contain the letters A, T, G, C
        - k= 3, as specified in the exam 
    """
    # Complete the function body below to answer question 3
    edge_counts = Counter()

    # opening the DNA and processing each sequence line by line 
    with open(dna_file, 'r', encoding="utf-8") as handle:
        for line in handle:
            seq = line.strip().upper() # remove whitespace and convert to uppercase
            
            # skiuping empty lines 
            if not seq: 
                continue

            # skipping sequences shorter than 4
            # a transition between two 3mers
            if len(seq) < 4:
                continue

            # ecxtracting all consecutive 3-mers and counting transitions
            kmers = [seq[i:i+3] for i in range(len(seq) - 2)]

            # counting transitions between consecutive 3-mers
            for i in range(len(kmers) - 1):
                edge = (kmers[i], kmers[i + 1])  # transition from kmer[i] to kmer[i+1]

                # only counting the transition if it is a valid edge in the De Brujin graph
                if g.has_edge(*edge):
                    edge_counts[edge] += 1
    # finding the edge with the highest count
    max_edge, max_count = edge_counts.most_common(1)[0]  # get the most common edge and its count

    return max_count, max_edge

def find_dbg_max_k(penguinpox_file="./data/penguinpox.fasta") -> tuple[int,tuple[str, str], int]:
    """Question 4 (hardest question, try last!)

        Find the largest value k of the De Brujin graph where at least one edge has a value greater than one (e.g., you observe the same transition more than once), using the penguinpox genome stored in `./data/penguinpox.fasta`

        return k, and as in Q2b, return the edge count, and connecting nodes
        Example output: (13, ('GCTG', 'CTGA'), 2)
    """
    # Complete the function body below to answer question 4
    # reading the fasta file and concatinating all sequences lines 
    seq_parts = []

    with open(penguinpox_file, 'r', encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith('>'):
                continue 
            seq_parts.append(line.upper())  # convert to uppercase
    genome = "".join(seq_parts)

    # A repeated transition requires at least teo consec kmers 
    # k must be at most len(genome - 1
    for k in range(len(genome) -1, 1, -1):
        edge_counts = Counter()

        # extractinga ll consec kmers 
        kmers =[genome[i:i + k] for i in range(len(genome) - k + 1)]

        # counting transitions between kmers 
        for i in range(len(kmers)-1):
            edge = (kmers[i], kmers[i+1])
            edge_counts[edge] += 1

        # keeping only repeated edges 
        repeated_edges = [(edge, count) for edge, count in edge_counts.items() if count > 1]
        if repeated_edges:
            # return the largest k and the first repeated edge found
            best_edge, best_count = max(repeated_edges, key=lambda x: x[1])  # get the edge with the highest count among repeated edges
            return k, best_edge, best_count
    
    raise ValueError("No repeated transitions found for any k")


if __name__ == '__main__':
    print(compute_properties(dna_adj_file="./data/dna_adj.csv"))
    test_gc()
    db_graph = create_db_graph(k=3)
    print(max_edge_count(db_graph, dna_file="./dna.txt"))
    print(find_dbg_max_k(penguinpox_file="./penguinpox.fasta"))
