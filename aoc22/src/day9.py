from collections import defaultdict

dirs = {'L':(-1,0), 'R':(1,0), 'U':(0,1), 'D':(0,-1)}

def part1(data):
	visited = set()

	hx,hy = 0,0
	tx,ty = 0,0
	for line in data:
		d, v = line.split()
		v = int(v)

		

		while v > 0:
			dx,dy = dirs[d]

			hx += dx
			hy += dy

			adj = [(hx+x, hy+y) for x in range(-1,2) for y in range(-1,2)]
			
			if not (tx,ty) in adj:
				tx = hx + (dx * -1)
				ty = hy + (dy * -1)
			
			visited.add((tx,ty))
			v -= 1

	return len(visited)

			





def part2(data):
	visited = set()

	knots = {x:(0,0) for x in range(10)}
	for line in data:
		d, v = line.split()
		v = int(v)
		
		dx,dy = dirs[d]
		
		while v > 0:
			hx,hy = knots[0]
			knots[0] = (hx+dx, hy+dy)

			pdx = dx
			pdy = dy
			for k,pos in knots.items():
				if k == 0: continue

				kx,ky = pos
				px,py = knots[k-1]

				adj = [(px+x, py+y) for x in range(-1,2) for y in range(-1,2)]

				if not (kx,ky) in adj:
					x = kx + pdx
					y = ky + pdy
					knots[k] = (x,y)

					pdx = x-kx
					pdy = y-ky
		
				
	
			visited.add((knots[9]))
			v -= 1
		
	
	return len(visited)


