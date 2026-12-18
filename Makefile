.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1986 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1986 demo
grafico:
	./bin/ara1986 grafico assets/grafico.svg
serve:
	./bin/ara1986 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1986 grafico /tmp/ara1986-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1986-grafico-check.svg
	./bin/ara1986 demo > /dev/null
	./bin/ara1986 shelf exemplo/shelf.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
