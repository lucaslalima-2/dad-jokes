_VENV = .venv

.PHONY: setup clean

setup:
	python3 -m venv $(_VENV)
	$(_VENV)/bin/pip install --upgrade pip
	$(_VENV)/bin/pip install -r requirements.txt

clean:
	rm -rf $(_VENV)