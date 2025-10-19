# Python Character for LithiBattleWASM
Character for LithiBattleWASM written in Python using componentize-py.
Requires Python 3.10 or newer.

### Usage
```
# Ensure your `python3` >= 3.10
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Compile your character
componentize-py --wit-path world.wit --world character-bindings componentize main -o pycharacter.wasm
```