from functools import lru_cache


def build_rectangles(points,n):
    area = -1
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            dx = x1 - x2
            dy = y1 - y2
            area1 = (abs(dx)+1) * (abs(dy)+1) 
            if area1 > area :
                area = area1
                # print("Points: (",x1,",",y1,") - (",x2,",",y2,"): ",area)
    return area


def read_points(filename):
    points = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            x_str, y_str = line.split(",")
            points.append((int(x_str), int(y_str)))
    return points


def build_rectangles_list(points, n):
    rects = {}
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]

            xa = min(x1, x2)
            xb = max(x1, x2)
            ya = min(y1, y2)
            yb = max(y1, y2)

            area = (xb - xa + 1) * (yb - ya + 1)
            key = (xa, ya, xb, yb)

            if key not in rects or area > rects[key]:
                rects[key] = area

    return [(area, (xa, ya), (xb, yb)) for (xa, ya, xb, yb), area in rects.items()]


def build_edges(points):
    edgesv = []
    edgesh = []
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]  

        if x1 == x2:
            # vertical
            if y1 < y2:
                edgesv.append(((x1, y1), (x2, y2)))
            else:
                edgesv.append(((x1, y2), (x2, y1)))
        elif y1 == y2:
            # horizontal
            if x1 < x2:
                edgesh.append(((x1, y1), (x2, y2)))
            else:
                edgesh.append(((x2, y2), (x1, y1)))
    return edgesv, edgesh



def make_point_tester(edgesv, edgesh):
    @lru_cache(maxsize=None)
    def inside(px, py):
        # 1) vertical lines wehen are on the same level
        for (x1, y1), (x2, y2) in edgesv:
            if px == x1 and y1 <= py <= y2:
                return True

        # 2) horizontal lines when are on same level
        for (x1, y1), (x2, y2) in edgesh:
            if py == y1 and x1 <= px <= x2:
                return True

        # 3) other ones
        cross = 0
        for (x1, y1), (x2, y2) in edgesv:
            if px < x1 and y1 <= py < y2:
                cross += 1

        return (cross % 2) == 1

    return inside

# idea: we just need to check the borders since 
# it is impossivel have holes on the set
def rectangle_is_valid(x1, y1, x2, y2, inside):
    # corners
    if not (inside(x1, y1) and inside(x1, y2) and inside(x2, y1) and inside(x2, y2)):
        return False

    # 1) TOP / BOTTOM
    for x in range(x1, x2 + 1):
        if not inside(x, y1):
            return False
        if not inside(x, y2):
            return False

    # 2) LEFT / RIGHT
    for y in range(y1, y2 + 1):
        if not inside(x1, y):
            return False
        if not inside(x2, y):
            return False

    return True


def bigger_rectangle(rect_list, inside):
    rect_list.sort(key=lambda t: t[0], reverse=True)

    # for area, _, _ in rect_list:
    #     print(area, end=", ")
    # print("---------------")

    for area, (x1, y1), (x2, y2) in rect_list:
        # print(area)
        if rectangle_is_valid(x1, y1, x2, y2, inside):
            return area
    return 0

def main(filename):
    points = read_points(filename)
    n = len(points)
    area = build_rectangles(points,n)
    print("Result 1:", area)



def main2(filename):
    points = read_points(filename)
    n = len(points)
    rect_list = build_rectangles_list(points, n)
    edgesv, edgesh = build_edges(points)
    inside = make_point_tester(edgesv, edgesh)

    area = bigger_rectangle(rect_list, inside)
    print("Result 2:", area)


if __name__ == "__main__":
    filename = "9/test.txt"
    filename = "9/input.txt"
    main(filename)
    main2(filename)
