.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1322 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1322 demo
grafico:
	./bin/ara1322 grafico assets/grafico.svg
serve:
	./bin/ara1322 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1322 grafico /tmp/ara1322-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1322-grafico-check.svg
	./bin/ara1322 demo > /dev/null
	./bin/ara1322 audit exemplo/registros.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
