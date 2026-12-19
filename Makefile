.PHONY: test verify

test:
	python3 -m unittest discover -s tests -v

verify:
	python3 src/verify.py --max-n 2000
