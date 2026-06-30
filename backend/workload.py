import math

def light_workload():

    total = 0

    for i in range(50000):
        total += math.sqrt(i)

    return total


def medium_workload():

    total = 0

    for i in range(200000):
        total += math.sqrt(i)

    return total


def heavy_workload():

    total = 0

    for i in range(800000):
        total += math.sqrt(i)

    return total