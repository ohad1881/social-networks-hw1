import random
import networkx as nx
import matplotlib.pyplot as plt

def WSM(n, k, p):
	G = nx.Graph()
	G.add_nodes_from(range(n))
	for i in range(n):
		for j in range(1, k//2 + 1):
			neighbor = (i + j) % n
			G.add_edge(i, neighbor)
	
	for i in range(n):
		for j in range(1, k//2 + 1):
			neighbor = (i + j) % n
			if random.random() < p:
				G.remove_edge(i, neighbor)
				possibles = list(set(range(n)) - {i} - set(G[i])) # all of i's neighboors
				new = random.choice(possibles)

				G.add_edge(i, new)



	return G

def how_many_nodes_between_us(G, nodes): # helper function
	count = 0

	for i in range(len(nodes)):
		for j in range(i+1, len(nodes)):
			if G.has_edge(nodes[i], nodes[j]):
				count += 1
	return count
def ACC(G):
	co = 0
	for i in range(len(G.nodes())):
		my_neighbors = list(G.neighbors(i))
		k = len(my_neighbors)
		edges_between_the_neighbors = how_many_nodes_between_us(G, my_neighbors)
		co += 2 * edges_between_the_neighbors / (k * (k-1))

	return co / G.number_of_nodes()



def main():
	G = WSM(10,4,0.3)
	nx.draw(G, with_labels=True)
	plt.show()
	print(ACC(G))
	print(nx.average_clustering(G)) # this is validation that CC returns the right avg clustering coefficient, delete later


if __name__ == "__main__":
    main()