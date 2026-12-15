import numpy as np

def scores(movies, taste):
    score = []
    for i in range(len(movies)):
        like = np.dot(movies[i], taste)
        score.append(like)
    return score
