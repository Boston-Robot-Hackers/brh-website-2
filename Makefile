.PHONY: build try test tests deploy help clean

help:
	@echo "Boston Robot Hackers Website — Available Commands:"
	@echo ""
	@echo "  make build    — Build the website to output/"
	@echo "  make try      — Build and start local server (http://localhost:8000)"
	@echo "  make test     — Run the full test suite"
	@echo "  make tests    — Alias for test"
	@echo "  make deploy   — Summarize changes, ask, commit, push to GitHub (triggers GitHub Pages deploy)"
	@echo "  make clean    — Remove output/ directory"
	@echo ""

build:
	uv run python build/build.py

try: build
	@echo "Stopping any existing server..."
	@pkill -f 'http.server' || true
	@sleep 1
	@echo "Starting server on http://localhost:8000"
	@cd output && python3 -m http.server 8000 > /dev/null 2>&1 &
	@sleep 2
	@echo "Opening browser..."
	@open http://localhost:8000 || xdg-open http://localhost:8000 || echo "Please visit http://localhost:8000 in your browser"
	@echo "Server running. Press Ctrl+C to stop."
	@wait

test tests:
	uv run pytest

deploy: test
	@echo "Building and pushing to GitHub..."
	uv run python build/build.py
	git add -A
	@echo ""
	@echo "Changes being published:"
	@git --no-pager diff --cached --stat --summary
	@echo ""
	@printf "Publish these changes? [y/N] "; read answer; \
	case "$$answer" in \
		y|Y|yes) ;; \
		*) echo "Not published. The changes are staged but not committed."; exit 1 ;; \
	esac
	git commit -m "Update website" || true
	git push

clean:
	rm -rf output/

.DEFAULT_GOAL := help
