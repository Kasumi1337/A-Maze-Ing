NAME = a_maze_ing.py

PYTHON = python3

run:
	@$(PYTHON) $(NAME) "config.txt"

lint:
	@$(PYTHON) -m flake8 .
	@$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

clean:
	@echo "Cleaning cache..."
	@find . -type d -name "__pycache__" -exec rm -rf {} +

fclean: clean
	@echo "Nothing else to clean"

re: fclean run

.PHONY: all clean run fclean re lint