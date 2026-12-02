with open('./input') as f:
    instructions = f.readline()

testcases = [
    'obbvb',
    'roygbv',
    'vbgyor',
    'vvvvvv'
]

# I'm sure there's a more elegant way to do this
distances = {
    'ro': 1,
    'ry': 2,
    'rg': 3,
    'rb': 4,
    'rv': 5,
    'rr': 6,
    'oy': 1,
    'og': 2,
    'ob': 3,
    'ov': 4,
    'or': 5,
    'oo': 6,
    'yg': 1,
    'yb': 2,
    'yv': 3,
    'yr': 4,
    'yo': 5,
    'yy': 6,
    'gb': 1,
    'gv': 2,
    'gr': 3,
    'go': 4,
    'gy': 5,
    'gg': 6,
    'bv': 1,
    'br': 2,
    'bo': 3,
    'by': 4,
    'bg': 5,
    'bb': 6,
    'vr': 1,
    'vo': 2,
    'vy': 3,
    'vg': 4,
    'vb': 5,
    'vv': 6,
}

for t in testcases:
    dist = 0
    t = 'r' + t  #always start at 'r'
    for i in range(len(t)-1):
        step = t[i:i+2]
        dist += distances[step]
    print(f'{t}:  {dist}')