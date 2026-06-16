import ray

ray.init()

@ray.remote
class Counter:
    def __init__(self):
        self.n = 0

    def inc(self):
        self.n += 1
        return self.n

c = Counter.remote()
print(f"{ray.get(c.inc.remote())=}")

