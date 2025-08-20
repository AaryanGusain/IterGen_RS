import sys
import os
from pathlib import Path

# Load environment variables if .env file exists
try:
    from dotenv import load_dotenv
    env_file = Path(__file__).parent / '.env'
    if env_file.exists():
        load_dotenv(env_file)
        print(f"Loaded environment from {env_file}")
except ImportError:
    print("python-dotenv not installed. Skipping .env file loading.")

# Add the itergen directory to Python path
itergen_path = os.path.join(os.path.dirname(__file__), 'itergen')
if itergen_path not in sys.path:
    sys.path.insert(0, itergen_path)
    print(f"Added IterGen path: {itergen_path}")

from itergen.main import IterGen

# Define a simple FOL grammar with proper start rule
grammar = """
start: formula
formula: predicate | quantified_formula
quantified_formula: quantifier variable predicate
predicate: foo_pred | bar_pred
foo_pred: "Foo(" term "," term ")"
bar_pred: "Bar(" term "," term "," term ")"
quantifier: "forall" | "exists"
term: variable | constant
variable: "x" | "y" | "z"
constant: "A" | "B" | "C"
%ignore " "
"""

print("Simple FOL Grammar:")
print(grammar)
print("\n" + "="*50)

# Initialize IterGen with a compatible HuggingFace model
try:
    print("Initializing IterGen...")
    
    # Get model from environment or use default
    model_id = os.getenv('DEFAULT_MODEL_ID', 'openai-gpt')
    print(f"Using model: {model_id}")
    
    # Try a different model - OpenAI GPT which might have older API compatibility
    iter_gen = IterGen(grammar=grammar, model_id=model_id)
    print("IterGen initialized successfully!")
    
    # Start generation
    prompt = "Generate a FOL formula:"
    print(f"\nPrompt: {prompt}")
    iter_gen.start(prompt)
    
    # Generate one formula
    print("\nGenerating formula...")
    generated_formula = iter_gen.forward(stop_symbol="formula", num=1)
    print("Generated Formula:", generated_formula)
    
    # View predicates in the current generation
    try:
        predicates = iter_gen.view("predicate")
        print("Predicates found:", predicates)
    except:
        print("Could not view predicates")
    
    # Try backtracking
    try:
        print("\nTrying backtrack...")
        iter_gen.backward("term", num=1)
        print("Backtracked by 1 term")
        
        # Generate alternative
        alternative = iter_gen.forward(stop_symbol="formula", num=1)
        print("Alternative formula:", alternative)
    except Exception as e:
        print(f"Backtrack failed: {e}")
        
except Exception as e:
    print(f"IterGen Error: {e}")
    print("Failed to initialize IterGen. Check model compatibility and dependencies.")
