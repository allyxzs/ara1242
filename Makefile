.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1242 demo
grafico:
	./bin/ara1242 grafico assets/grafico.svg
serve:
	./bin/ara1242 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1242 grafico /tmp/ara1242-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1242-grafico-check.svg
	./bin/ara1242 demo > /dev/null
	./bin/ara1242 panel exemplo/meses.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
