import random
from typing import Optional


class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_pos: tuple[int, int],
        seed: int,
        perfect: bool,
    ) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit_pos = exit_pos
        self.perfect = perfect
        self.seed = seed
        self.grid: list[list[int]] = []
        self.pattern_cells: set[tuple[int, int]] = set()
        for i in range(height):
            self.grid.append([0xF] * width)

    def generate(self) -> None:
        random.seed(self.seed)
        self.add_42_pattern()
        if not self.perfect:
            self.make_imperfect()
        self.blocked: set[tuple[int, int]] = set(self.pattern_cells)

        visited: set[tuple[int, int]] = set(self.pattern_cells)
        visited.add(self.entry)
        directions = [
            (0, -1, 0b0001, 0b0100),  # Nord
            (0, +1, 0b0100, 0b0001),  # Sud
            (+1, 0, 0b0010, 0b1000),  # Est
            (-1, 0, 0b1000, 0b0010),  # Ouest
        ]

        stack: list[tuple[int, int]] = [self.entry]
        while stack:
            next_p: list[tuple[int, int, int, int]] = []
            cx, cy = stack[-1]
            for dx, dy, bit_cur, bit_next in directions:
                nx = cx + dx
                ny = cy + dy
                if (nx, ny) in self.pattern_cells:
                    continue
                if (
                    0 <= nx < self.width
                    and 0 <= ny < self.height
                    and (nx, ny) not in visited
                    and (nx, ny) not in self.pattern_cells
                ):
                    next_p.append((nx, ny, bit_cur, bit_next))
            if next_p:
                nx, ny, bit_cur, bit_next = random.choice(next_p)
                self.grid[cy][cx] &= ~bit_cur
                self.grid[ny][nx] &= ~bit_next
                stack.append((nx, ny))
                visited.add((nx, ny))
            else:
                stack.pop()
        for x in range(self.width):
            self.grid[0][x] |= 0b0001       # bord Nord
            self.grid[self.height - 1][x] |= 0b0100  # bord Sud
        for y in range(self.height):
            self.grid[y][0] |= 0b1000              # bord Ouest
            self.grid[y][self.width - 1] |= 0b0010  # bord Est
        ex, ey = self.entry
        if ey == 0:
            self.grid[ey][ex] &= ~0b0001  # Nord
        if ey == self.height - 1:
            self.grid[ey][ex] &= ~0b0100  # Sud
        if ex == 0:
            self.grid[ey][ex] &= ~0b1000  # Ouest
        if ex == self.width - 1:
            self.grid[ey][ex] &= ~0b0010  # Est
        qx, qy = self.exit_pos
        if qy == 0:
            self.grid[qy][qx] &= ~0b0001  # Nord
        if qy == self.height - 1:
            self.grid[qy][qx] &= ~0b0100  # Sud
        if qx == 0:
            self.grid[qy][qx] &= ~0b1000  # Ouest
        if qx == self.width - 1:
            self.grid[qy][qx] &= ~0b0010  # Est

    def to_hex(self) -> list[str]:
        result = []
        for row in self.grid:
            result.append("".join(format(cell, "X") for cell in row))
        return result

    def solve(self) -> list[str]:
        from collections import deque

        queue: deque[tuple[int, int]] = deque([self.entry])
        directions = [
            (0, -1, 0b0001, 0b0100, "N"),  # Nord
            (0, +1, 0b0100, 0b0001, "S"),  # Sud
            (+1, 0, 0b0010, 0b1000, "E"),  # Est
            (-1, 0, 0b1000, 0b0010, "W"),  # Ouest
        ]
        came_from: dict[
            tuple[int, int],
            Optional[tuple[int, int, str]]
        ] = {self.entry: None}
        while queue:
            cx, cy = queue.popleft()
            if (cx, cy) == self.exit_pos:
                break
            for dx, dy, bit_cur, bit_nei, letter in directions:
                nx, ny = cx + dx, cy + dy
                if (
                    0 <= nx < self.width
                    and 0 <= ny < self.height
                    and (nx, ny) not in self.pattern_cells
                    and not (self.grid[cy][cx] & bit_cur)
                    and (nx, ny) not in came_from
                ):
                    came_from[(nx, ny)] = (cx, cy, letter)
                    queue.append((nx, ny))
        path: list[str] = []
        current = self.exit_pos
        while came_from[current] is not None:
            prev = came_from[current]
            assert prev is not None
            cx, cy, letter = prev
            path.append(letter)
            current = (cx, cy)
        path.reverse()
        return path

    def check_compatibility(self) -> None:
        if self.entry in self.pattern_cells:
            raise Exception(
                f"You can't put the entry inside the 42 pattern. "
                f"Avoid these coords: {self.pattern_cells}"
            )

    def add_42_pattern(self) -> set[tuple[int, int]]:
        if self.width < 7 or self.height < 7:
            return set()
        start_x = (self.width - 7) // 2
        start_y = (self.height - 5) // 2
        four = [
            (0, 0), (0, 1), (0, 2),
            (1, 2),
            (2, 2), (2, 3), (2, 4),
        ]

        two = [
            (4, 0), (5, 0), (6, 0),
            (6, 1),
            (4, 2), (5, 2), (6, 2),
            (4, 3),
            (4, 4), (5, 4), (6, 4),
        ]
        all_coords = four + two

        for dx, dy in all_coords:
            x, y = start_x + dx, start_y + dy
            if 0 <= x < self.width and 0 <= y < self.height:
                self.pattern_cells.add((x, y))
        for (x, y) in self.pattern_cells:
            self.grid[y][x] |= 0b1111
        for dx, dy, _, _ in [
            (0, -1, 0, 0), (0, 1, 0, 0),
            (1, 0, 0, 0), (-1, 0, 0, 0),
        ]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                self.grid[ny][nx] |= 0
        try:
            self.check_compatibility()
        except Exception as err:
            raise err
        return self.pattern_cells

    def make_imperfect(self) -> None:
        directions = [
            (0, -1, 0b0001, 0b0100),
            (0, +1, 0b0100, 0b0001),
            (+1, 0, 0b0010, 0b1000),
            (-1, 0, 0b1000, 0b0010),
        ]
        for i in range(self.width * self.height // 10):
            cx = random.randint(0, self.width - 1)
            cy = random.randint(0, self.height - 1)
            dx, dy, bit_cur, bit_next = random.choice(directions)
            nx, ny = cx + dx, cy + dy
            if (
                0 <= nx < self.width
                and 0 <= ny < self.height
                and (cx, cy) not in self.pattern_cells
                and (nx, ny) not in self.pattern_cells
            ):
                self.grid[cy][cx] &= ~bit_cur
                self.grid[ny][nx] &= ~bit_next
