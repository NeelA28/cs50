import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    #if len(sys.argv) != 2:
        #sys.exit("Usage: python pagerank.py corpus")
    #corpus = crawl(sys.argv[1])
    corpus = {'1': {'2'}, '2': {'3', '1'}, '3': {'2', '4', '5'}, '4': {'1', '2'}, '5': set()}
    '''
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    '''
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    prob = dict()
    links = corpus.get(page)
    if len(links) == 0:
        for name in corpus:
            prob[name] = 1/len(corpus)
    else:
        for name in links:
            prob[name] = 0.85/len(links) + 0.15/len(corpus)
        for name in corpus:
            if name not in links:
                prob[name] = 0.15/len(corpus)
    return prob


    #raise NotImplementedError


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    sample = [random.choice(list(corpus))]

    for i in range(1,n):
        prob = transition_model(corpus,sample[-1],damping_factor)
        rand = random.choices(list(prob.keys()),weights=list(prob.values()),k=1)
        sample.append(rand[0])

    rank = dict()
    for name in corpus:
        count = 0
        for i in sample:
            if name == i:
                count = count + 1
        rank[name] = count/n

    return rank

    #raise NotImplementedError


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    n = len(corpus)
    pagerank = {page: 1 / n for page in corpus}
    new_pagerank = pagerank.copy()

    converged = False
    while not converged:
        converged = True
        for page in corpus:
            total = sum(pagerank[link] / len(corpus[link]) for link in corpus if page in corpus[link])
            new_pagerank[page] = (1 - damping_factor) / n + damping_factor * total

            if abs(new_pagerank[page] - pagerank[page]) > 0.001:
                converged = False

        pagerank = new_pagerank.copy()

    return pagerank


    raise NotImplementedError


if __name__ == "__main__":
    main()
